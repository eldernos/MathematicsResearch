# Phase 86 E · Harmonic recheck

**Accept as a paper proof of the linear harmonic claim.** On the cube-root law, and separately on Harmonic86, every integer character of a finite mix of the triangular, additive and rational allocations that is nonconstant on the five-factor domain has vanishing Weyl average. Seven jointly absolutely normal coordinates are available for one proper nonempty set, and for seven separately chosen proper nonempty sets. The revisions R1–R5 of the [harmonic challenge](E-harmonic.md) are present and sufficient. **EqualRate86 still lacks the new centered estimate.** Polynomial D86-H remains open. **No new digit statistic for unchanged ln 2, π² or ζ(3)** (BC-09, BC-12, BC-22). No status changes.

Independent fresh AI recheck against [dispatch E](../../docs/phase86-dispatch.md), the repaired [Harmonic.md](../../notes/phase86/Endpoints/Harmonic.md), the [harmonic challenge](E-harmonic.md), [endpoint recheck 1](E-recheck-1.md), the [endpoint note](../../notes/phase86/Endpoints/README.md) and the actual [Mixed theorem](../../notes/phase86/Mixed/README.md) with [EqualRate86](../../notes/phase86/Mixed/Selector.md). I reconstructed the clock, freezing, derivative and mesh constants, mixed restrictions, cancellation order, seven-set elimination and deterministic scope from the definitions, then compared them with the repaired note. Cross-model review is not independent human peer review. Finite checks establish only finite facts.

## Pins and disposition

| Object | Verified revision or tree |
| --- | --- |
| Recheck base | `2bb7227b8bc514567193ba63ea9708101da0cef2`, tree `08b6771631db3c747fad021bc66e5cf0e1b427f0` |
| Target note pin | `7fafcd23a41ae296c49c2ac703060f6c40612ee7`, tree `8bc589fdc06c8de8570f591014b7487e03dc4f1e` |
| Harmonic.md blob at both pins | `5bdcec2b43d92e31d4a2942b55dd7ceb64bf6641` |
| Mixed tree at both pins and at `e18137d9` | `a28a24cf5d0e37218fdabdae48f1b2e7f7a6a073` |
| Mixed README / Selector blobs | `a9e7f5b9a81dfbc9b7993e256e0cb6567f79c379` / `4706fa0201002196fcc043f2ed097fd1762b5299` |
| Endpoints tree at `7fafcd23` / `2bb7227b` | `07bc4d99642ed97b3a941c745b3dcf093708455c` / `63ac63de8505dfc242c9c62e0b2e7b1087aacb2c` |
| [E-harmonic](E-harmonic.md) / [E-recheck-1](E-recheck-1.md) / [E-review](E-review.md) | `9c85f3a35125999612eccae32a4065c5cd6e238d` / `a510c4644f2e655acb786784a33f6b323d469fce` / `bba7d14abc529ba621a84ee627af865e170c8890` |

The two commits share a message. Their parents and full trees differ: `7fafcd23` sits on `fc2e9cff`, while `2bb7227b` sits on `5105bab7`. Harmonic.md is byte-identical. Mixed is identical to the repaired D pin used by E. The endpoint trees differ only in README and HailReplay wording recorded by E-recheck-1; those files are not the target of this recheck. Working tree at the recheck base was clean. LF SHA-256 of Harmonic.md is `13595304ab8743184f67a683a03d9c6ce35d9bb4b37504f550a230b77b9fa14e`.

| Claim | Verdict | First unmet step or defect |
| --- | --- | --- |
| R1 five-factor domain and prefactor independence | Accept | None |
| R2 seven-coordinate elimination, one set and independent sets | Accept | None |
| R3 mesh with \(C_N\), derivative and discretization constants | Accept | None |
| R4 harmonic comparison \(\lvert H_m-H_N-\log(m/N)\rvert\le 1/N\) | Accept | None |
| R5 Harmonic86 tag-2 grammar, negative shifts, zero-branch coverage | Accept | None |
| Clock, tails, true head, ordinary lower orders | Accept | Finite controls remain toy-scale |
| Freeze \(G(m)\) with \(C_N\) kept in the phase | Accept | Implied constant not claimed asymptotically |
| Mixed restrictions, cancellation order | Accept | Polynomial tests in \(U_1,U_2\) remain open |
| Linear harmonic theorem on the random law | Accept | Paper proof |
| Harmonic86 | Accept | Paper proof; no implementation |
| EqualRate86 for \(P^r,Z^r\) | Conditional | Centered prefix estimate on the unmodified history |
| Polynomial D86-H | Open | The argument is linear in \(U_1,U_2\) |
| Prefix, E2-M and B4(ii) for (R) | Paper deduction from the linear premise | README §§5–6 already carry the defect scale |
| Unchanged totals | Open | Constant row; full set has no label gap |

**Strongest supported statement.** Almost surely on the cube-root law, simultaneously for every finite list of label sets chosen after the draw, every integer base \(b\ge 2\) and every integer character of any mix of (T), (A) and (R), a restriction that is nonconstant on the product of the three ordinary affine factors with the two harmonic factors \(U_1,U_2\) has vanishing average of \(e(b^n\cdot)\). The same holds on one Harmonic86 stream. Consequently, for any seven nonempty proper sets \(S_1,\ldots,S_7\),

~~~math
\bigl(L(S_1),P^{\mathrm t}(S_2),Z^{\mathrm t}(S_3),P^{\mathrm a}(S_4),Z^{\mathrm a}(S_5),P^{\mathrm r}(S_6),Z^{\mathrm r}(S_7)\bigr)
~~~

is jointly absolutely normal. The five-coordinate theorem E1-TA is the case of vanishing harmonic coefficients. EqualRate86 still covers the five ordinary coordinates and \(L(S)\), and still does not cover the two harmonic coordinates.

## 1. Domain, totals and actual Mixed

Write \(U_j(S)=\sum_{n\in S'}2^{-n}H_n^j/n\) for \(j=0,1,2\), so \(U_0(S)=L(S)\), \(P^r(S)=12U_1(S)\) and \(Z^r(S)=(8/7)U_2(S)\). The paired prefactor on an odd slot \(m\) is

~~~math
G_j(m)=\frac{H_m^j}m+\frac{H_{m+1}^j}{2(m+1)}\sim\frac{3(\log m)^j}{2m}.
~~~

The five functions \(A_1,G_1,G_2,A_2,A_3\) are linearly independent on the odd slots. After multiplying by \(m\), division by \((\log m)^2\) isolates \(G_2\); the remaining combination divided by \(\log m\) isolates \(G_1\); then \(m^s A_s(m)\to 3/2\) eliminates \(A_1,A_2,A_3\) in order. An exact rank check on five odd slots gave rank 5. Adjoining \(G_1\) to \(A_1,A_2,A_3\) raised the rank from 3 to 4. Sharing \(L(S)=U_0(S)\) is required.

The identity domain is the product

~~~math
(Lc_0+V)\times(Dc_0+V)\times(Tc_0+V)\times((\pi^2/12)c_0+V)\times((7\zeta(3)/8)c_0+V).
~~~

This is a domain for identities. The five random vectors need not be independent, and not every point need be realized. For one nonempty proper set each factor is a free scalar, so the product is \(\mathbb R^5\).

The classical totals remain the E0 evaluations. [DLMF 25.12.6](https://dlmf.nist.gov/25.12#E6) is the dilogarithm reflection used there. These identities do not place \(G_1\) or \(G_2\) among D’s sources: Mixed §2 builds an echelon basis of strictly proper rational functions and packet powers \(A_s\), and a nonzero reduced combination has a pure leading inverse power. EqualRate86 tags are only 0 and 1. Harmonic.md correctly treats D86-H as stronger than the linear premise needed for (R), and correctly refuses to transfer a random conclusion onto EqualRate86.

E-recheck-1 left Harmonic.md unadjudicated and accepted E1-R only as an implication from the linear premise. That premise is the theorem reconstructed here. The E-recheck-1 wording repairs P1–P5 concern the endpoint README, not this note.

## 2. Cancellation order and mixed restrictions

Fix a mixed character of a finite list of (T), (A) and (R) coordinates. The ordinary part may be polynomial; the harmonic part is linear. Combine membership coefficients of each \(U_j\). A constant harmonic column is equivalent to vanishing on \(V\) and enters the intercept through a total in \(\mathbb Q(L,D,T)\). If both harmonic columns disappear, D applies on the random event, and Harmonic86 still scores D’s tests on the zero branch.

Otherwise let \(d\in\{1,2\}\) be the largest surviving harmonic index. Then \(G_d(m)\) dominates \(A_1,A_2,A_3\) by a positive power of \(\log m\). A nonvanishing ordinary derivative is unnecessary. This covers mixed rows such as a triangular coordinate plus a harmonic coordinate, including restrictions whose ordinary derivatives vanish at the realized point. After linearization at the head through \(N-1\), ordinary orders two and three in the increments may be dropped; ordinary order one must remain in the constant term of \(P\), because the harmonic clock scales \(2^h\sim N/R^d\) and a window of width \(W\) then carries an order-one contribution of size \(2^{2W}/R^d\).

The clock

~~~math
h=\lfloor\log_2(N/R^d)\rfloor,\qquad \beta=2^h R^d/N\in(1/2,1],\qquad R=H_N,
~~~

is the dyadic clock with the extra factor \(R^{-d}\). Exact checks for \(1\le r\le 8\) and \(d\in\{1,2\}\) gave \(\beta\in(1/2,1]\), including \(h=-1\) at \(N=3\), \(d=2\), where \(H_3=11/6\) and \(N/H_3^2=108/121\). The Harmonic86 integer predicate reproduced the same \(h\). Since \(R\sim\log N\), one has \(h=O(\log N)\) and eventually \(h\ge 0\). Discarded starts remain \(o(N)\) even with a negative shift, and \(W=MK\) complete blocks still fit in \((l,B]\) under the cuts \(l=B-2W\), \(u=B+W\). For \(r\ge 5\) and \(b=2\), retained starts existed.

Unscaled tails after a cut \(y\ge N\) are \(O(2^{-y}R^d/N)\). Scaled tails at \(u\) are \(O(2^{-W})\); scaled increments after \(l\) are \(O(2^{2W})\). The true head through \(l\) is retained. Linearization costs \(O(2^{2W-N}R^d/N)=o(1)\).

## 3. Derivative, freezing and mesh constants

Integral comparison gives, for \(m\ge N\),

~~~math
0\le\log(m/N)-(H_m-H_N)\le\frac1N-\frac1m\le\frac1N,
~~~

hence \(\lvert H_m-H_N-\log(m/N)\rvert\le 1/N\). Certified logarithm enclosures confirmed this at several pairs \((N,m)\). For \(m=B-1-2i\), both \(m\) and \(m+1\) lie within \(\lvert h\rvert+2W+2\) of \(x\), including negative \(h\). Replacing harmonic numbers and scaled reciprocals therefore costs \(O((1+\lvert h\rvert+W)/N)\). With \(C_N(v)=P(R+\log v)/(a_d R^d)\) kept in

~~~math
T(v)=\beta 2^{\theta(v)}C_N(v)/v,
~~~

the turn difference is \(2^{1+2i}\frac32 a_d T(v)\) up to that relative error. Independent polynomials \(z\), \(5+z\), \(z^2\), \(z^2-z\), \(z^2-2z+1\) and \(-z^2+2z+3\) all met the note’s toy bound \(10\cdot 2^{1+2i}(1+\lvert h\rvert+W)/N\) at \(N=3^7\). The committed control \(P(z)=z^d-z^{d-1}\) reproduced shifts 8 and 4 and nine slots per degree. Dropping \(C_N\) on \(P(z)=z^2-z\) produced a window error about thirty-nine times the error that keeps \(C_N\).

The derivatives are

~~~math
C_N'=\frac{P'(z')}{v a_d R^d},\qquad
C_N''=\frac{P''(z')-P'(z')}{v^2 a_d R^d},
~~~

both \(O(1/R)\) for degree at most 2. On \([1,3]\), eventually \(1/2\le C_N\le 2\), so \(1/12\le T\le 8\),

~~~math
(\log T)'=A\log 2-1/v+O(1/R),\qquad
(\log T)''=1/v^2+O(1/R)\ge 1/18
~~~

once \(\lvert(\log C_N)''\rvert\le 1/18\). The threshold \(\lvert A\rvert\ge 4/\log 2\) is D’s order-one threshold at radix two. For large \(\lvert A\rvert\), substitution costs \(O(W/\lvert A\rvert)\) per piece and \(O(W)\) in all. For bounded \(\lvert A\rvert\), the set where the absolute logarithmic derivative is at most \(W^{-1/2}\) has length at most \(36W^{-1/2}\), because the curvature is at least \(1/18\). Elsewhere \(\lvert T'\rvert\ge W^{-1/2}/12\). Discretization costs \(O(\Delta(1+\lvert A\rvert)(W^2+W2^{2W}))=o(1)\) per progression. The Cauchy–Schwarz count is \(O(W^{-1/8})\). Period one makes a single fresh block sufficient. Witness labels must differ in the top harmonic coefficient. The second-moment identity held on a tiny block. D’s stride \(\lceil(3W+2)/\alpha\rceil\) and summable martingale bound then give one event for all finite restrictions, after a countable union over bases, rows and clocks. The realized pattern is inserted afterwards.

The mesh formulae for \(\Delta\), \(A\) and \(\theta(v)\) agree with D §4 at samples: the unreduced argument is \(x-h-2aj\), and \(B\) even makes this congruent to the discrete \(\theta\) modulo 2. The integer identity \(\lfloor(x-h)/2\rfloor=\lfloor(\lfloor x\rfloor-h)/2\rfloor\) holds because \(h\) is an integer.

## 4. Seven independently chosen proper sets

For each nonempty proper \(S_a\) some \(v\in V\) has \(v_a\neq 0\). If a character \(p\) of the seven-tuple is constant on the product, motion in the \(U_2\) factor with \(v_7\neq 0\) forces \(p_7=0\) by the slope \((8/7)p_7 v_7\). Motion in \(U_1\) likewise forces \(p_6=0\). The remaining five-character is E1-TA, including the different-sets elimination: cubic then quadratic terms in the \(L\) factor kill \(Z^{\mathrm t}\) and \(P^{\mathrm t}\), then motions in \(T\), \(D\) and \(L\) kill the additive coordinates. The same elimination works for one common set. Repeating \(L(S)\) as an eighth coordinate gives a zero difference.

An exhaustive check of all 78,124 nonzero integer characters in \(\{-2,\ldots,2\}^7\) found no surviving constant row for one set. All 128 tuples of proper sets on two atoms, all 279,936 tuples of complementary patterns on three atoms, and 4,000 random seven-tuples on three atoms had rank 7. Complementary \(P^r(S)+P^r(S^c)\) remained constant, as required. The full set made every membership column constant. Mixed \(Z^{\mathrm t}(S)+Z^{\mathrm r}(S)\) remained nonconstant for a proper set.

Constant rows such as \(P^r(S)+P^r(S^c)=\pi^2\) are excluded from the cancellation claim. Complementary pairs remain admissible as proper sets.

## 5. Deterministic scope

Harmonic86 keeps EqualRate86’s strings, codes, surrogate, permutation order and tie rule, rejects the empty string, reads a prefix bit, and on bit 1 replaces the one-branch clock by the harmonic shift. Tag 2 is invalid on bit 0. On bit 1 the only new source is \((2,1,0,2,j)\) with \(j\in\{1,2\}\), paying \(2^{-m}G_j(m)\) exactly. The integer comparison for \(h\) allows negative shifts and equality at the lower endpoint. Floor division is used for negative differences. Both retention inequalities are applied even in early shells.

A fixed valid D description prefixed by 0 has finite rank and remains present once \(r\) and \(K\) are large enough. Each valid bit-1 description likewise remains. After constant removal, ordinary inputs use tag 1 and remaining harmonic inputs use tag 2. Clearing rational coefficients gives an integer polynomial numerator. Both branches enter one potential. Factorial denominators through \(3N\) preserve the cold cost \(N^{2+o(1)}\) phase visits per shell with polynomial bit cost per visit, in the numerical query index. No implementation, no stream equality with EqualRate86, LS-44 or LS-47, and no practical onset are claimed.

For EqualRate86 itself the first missing implication is a centered prefix estimate for these harmonic tests on its actual history. The Mixed selector never scores tag-2 inputs, so the random theorem and Harmonic86 do not fill that gap.

## 6. Prefix, exceptional rows and the unchanged constants

README §6 already records the harmonic defect scale. Projection onto (R) supplies E1-R, hence E2-M for (R) and the per-set finiteness in B4(ii) on these two histories. One additive complementary pair therefore has joint orbit Haar times the law of \(\gamma\), and is jointly normal in base \(b\) if and only if \(\gamma\) is. That is the LS-38 shape, now for the rational weights. It forces no new statistic of \(\gamma\).

B1–B3 are magnitude comparisons and do not need the new cancellation. A uniform onset along larger proper unions would still pass to the total. Head-oblivious transfer remains vacuous on the overlapping range of B3. Limits through cofinite subsums still supply no uniformity for the unchanged row. The unchanged totals remain open. The constant row has forecast modulus one. Finite prefixes, including the toy freezing table, establish finite facts only.

## 7. Hail evidence

Private mode-700 scratch on Hail, Linux 7.0.0-43-generic, Python 3.14.4. The independent checker was transferred over SSH with LF endings and run in empty child directories under `python3 -I -B -u` and `python3 -I -B -O -u`. Both wrote empty standard error. The transcripts matched. Scratch was then removed. SHA-256 of the checker `fcfbcf7170c69c9fd4e752f82b0f69bfa7754d4dd4a6ba97cd984f6d54b87e00`; of the common transcript `4bcca4d2b2a37f251fbecbc777b33bc26d6076e650314ec8fe55f2b74910d315`. The run performed 284,881 exact checks and printed `OK`.

These checks cover clocks through \(r=8\), the integer predicate, harmonic comparison, freezing for independent and mixed polynomials, the committed nine-slot control, \(C_N\) and \(T\) ranges at \(N=3^7\), tail majorants, ordinary order-two scaled cost, prefactor rank, the seven-character sample, independent-set ranks, mixed restrictions, the complementary and full-set controls, the sampling identity, and the need to retain ordinary order one. They do not prove the asymptotic mesh, the selector, or any digit law.

## 8. Disposition of R1–R5 and new issues

1. **R1.** Applied. The note states linear independence of \(A_1,G_1,G_2,A_2,A_3\) and the five-factor product sharing \(U_0=L\).
2. **R2.** Applied. The five-factor elimination is written for one set and for seven independently chosen sets. The earlier sentence naming a constant row on \(\mathbb R^5\) is gone.
3. **R3.** Applied. D §4 is re-expanded with the \(C_N\) derivatives, the threshold \(4/\log 2\), the curvature \(1/18\), the bad-set length \(36W^{-1/2}\) and the discretization count with \(W\).
4. **R4.** Applied. The integral comparison is written out, and the freeze error uses \(\lvert h\rvert\).
5. **R5.** Applied. Tag-2 grammar, the integer comparison for \(h\), negative shifts and zero-branch coverage of every fixed D description are written out.

No new blocking issue appeared. The lower-edge parenthetical still writes \(\max(0,h+2W+2)\) rather than \(\lvert h\rvert\); the combined discarded-start bound already uses \(\lvert h\rvert\), and a negative shift makes the lower cut easier, so the parenthetical is the sharper lower-edge estimate. The endpoint README and interface still label the harmonic argument as awaiting review; that is an integration label, not a defect in Harmonic.md.

## Limitations

This recheck does not formalize the mesh in Lean, implement Harmonic86, or identify any two label streams. It does not extend the argument to polynomial tests in \(U_1,U_2\), to unmodified EqualRate86, or to the digits of the totals. Cross-model review is not independent human peer review.
