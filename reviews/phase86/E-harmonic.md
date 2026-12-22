# Phase 86 E · Independent challenge of the harmonic allocation

**Accept with revisions as a paper proof of the linear harmonic claim.** On the cube-root law, and separately on Harmonic86, every integer character of a finite mix of the triangular, additive and rational allocations that is nonconstant on the five-factor domain has vanishing Weyl average. In particular seven jointly absolutely normal coordinates are available for one proper nonempty set, and for seven separately chosen proper nonempty sets. The [E review](E-review.md) left the rational allocation conditional; that linear premise is now supplied on those two histories. **EqualRate86 still lacks the new centered estimate.** Polynomial D86-H remains open. **No new digit statistic for unchanged ln 2, π² or ζ(3)** (BC-09, BC-12, BC-22). No status changes.

Independent AI challenge against [dispatch E](../../docs/phase86-dispatch.md) and the actual [Mixed theorem](../../notes/phase86/Mixed/README.md), [EqualRate86](../../notes/phase86/Mixed/Selector.md) and [endpoint note](../../notes/phase86/Endpoints/README.md). I rederived the clock, freezing, mesh and character steps from the definitions, then compared them with [Harmonic.md](../../notes/phase86/Endpoints/Harmonic.md). Cross-model review is not independent human peer review. Finite checks establish only finite facts.

## Pins and disposition

| Object | Verified revision or tree |
| --- | --- |
| Challenge base | `3b15ab2b851c2daf1fd1dd4a26d3163c903887c2`, tree `478fe65e19a3fecac67c22a2a0d51a8ac6b63bf8` |
| Target note pin | `0c26ef60295564c91a5be14e4046f8642cc5ae1b`, tree `ce3760bf9e13e8ee24718fe90aa8fed516bcfe3a` |
| Endpoints at both pins | `7625d7bdf35200aa4cb5a2800291fdc979c6ddbc` |
| Harmonic.md blob at both pins | `80fa5c4c3127fea752ab1634c3c233a17aa92a44` |
| Mixed at both pins and at `e18137d9` | `a28a24cf5d0e37218fdabdae48f1b2e7f7a6a073` |
| [E review](E-review.md) | blob `bba7d14abc529ba621a84ee627af865e170c8890` |
| [D proof](D-review.md) and [selector](D-selector.md) reviews | Mixed tree identical to the repaired D pin |

The two commits share a message and the same endpoint tree. Their parents and full trees differ: `0c26ef60` sits on repair base `4e36506b`, while `3b15ab2b` sits on coordinator tip `2359c627`. Harmonic.md is byte-identical. Working tree at the challenge base was clean. LF SHA-256 of Harmonic.md is `4ce3ba6783598a1100d42e29896e87edadea929fc2394ba97a28c360942325f3`.

| Claim | Verdict | First unmet step or defect |
| --- | --- | --- |
| Clock, tails, true head, ordinary lower orders | Accept | None in the estimates. Write the comparison for \(H_m\). |
| Freeze \(G(m)\) with \(C_N\) kept in the phase | Accept | Finite control is toy-scale only, as the note says. |
| Mesh, sampling, one event | Accept with revisions | D §4 is cited rather than re-expanded for the \(C_N\) perturbation. |
| Linear harmonic cancellation, mixed allocations | Accept with revisions | Product domain and prefactor independence are used, not stated. |
| Seven coordinates, one set and independent sets | Accept with revisions | The sentence “constant row on \(\mathbb R^5\)” misnames the domain. |
| Harmonic86 | Accept with revisions | Tag-2 grammar and negative shifts are compressed. |
| EqualRate86 for \(P^r,Z^r\) | Conditional | Centered prefix estimate on the unmodified history. |
| Polynomial D86-H | Open | The argument is linear in \(U_1,U_2\). |
| Prefix, E2-M and B4(ii) for (R) | Paper deduction from the linear premise | README §§5–6 already carry the defect scale. |
| Unchanged totals | Open | Constant row; full set has no label gap. |

**Strongest supported statement.** Almost surely on the cube-root law, simultaneously for every finite list of label sets chosen after the draw, every integer base \(b\ge 2\) and every integer character of any mix of (T), (A) and (R), a restriction that is nonconstant on the product of the three ordinary affine factors with the two harmonic factors \(U_1,U_2\) has vanishing average of \(e(b^n\cdot)\). The same holds on one Harmonic86 stream. Consequently, for any seven nonempty proper sets \(S_1,\ldots,S_7\),

~~~math
\bigl(L(S_1),P^{\mathrm t}(S_2),Z^{\mathrm t}(S_3),P^{\mathrm a}(S_4),Z^{\mathrm a}(S_5),P^{\mathrm r}(S_6),Z^{\mathrm r}(S_7)\bigr)
~~~

is jointly absolutely normal. The five-coordinate theorem E1-TA is the case of vanishing harmonic coefficients. EqualRate86 still covers the five ordinary coordinates and \(L(S)\), and still does not cover the two harmonic coordinates.

## 1. Domain, totals and prior work

Write \(U_j(S)=\sum_{n\in S'}2^{-n}H_n^j/n\) for \(j=0,1,2\), so \(U_0(S)=L(S)\), \(P^r(S)=12U_1(S)\) and \(Z^r(S)=(8/7)U_2(S)\). The paired prefactor on an odd slot \(m\) is

~~~math
G_j(m)=\frac{H_m^j}m+\frac{H_{m+1}^j}{2(m+1)}\sim\frac{3(\log m)^j}{2m}.
~~~

These five functions \(A_1,G_1,G_2,A_2,A_3\) are linearly independent on the odd slots: after multiplying by \(m\), the logarithmic degrees \(0,1,2\) and the remaining powers \(m^{-1},m^{-2}\) separate at infinity. An exact rank check on five odd slots confirmed rank 5. The same labels therefore support a product of five affine factors. Sharing \(L(S)=U_0(S)\) is required; a sixth copy of \(L\) would be a duplicate row.

The classical totals are the evaluations already checked in E0. [DLMF 25.12.6](https://dlmf.nist.gov/25.12#E6) gives the dilogarithm reflection, hence \(\mathrm{Li}_2(1/2)=\pi^2/12-(\ln 2)^2/2\). The generating functions \(\sum H_n x^n/n=\mathrm{Li}_2(x)+\frac12\log^2(1-x)\) and the companion square identity at \(x=1/2\) give \(\pi^2=12\sum H_n/(n2^n)\) and \(\zeta(3)=(8/7)\sum H_n^2/(n2^n)\). [MathWorld’s dilogarithm page](https://mathworld.wolfram.com/Dilogarithm.html) is a secondary locator only. These identities do not place \(G_1\) or \(G_2\) among D’s rational or inverse-power sources: a nonzero reduced combination in D has a pure leading inverse power on each residue, while \(H_m\sim\log m\).

D’s theorem at Mixed tree `a28a24cf` covers every polynomial over \(\mathbb Q(L,D,T)\) in the ordinary packets. It does not cover harmonic inputs. LS-47 treats inverse first powers and mixed radices. LS-50 gives marginals. LS-38(2) is the scalar additive pair law. LS-41 converts a pair law into binary carry statements. GF-545 tests literal ln 2 and π heads. None of those results estimates a moving window for \(H_m^j/m\). Harmonic.md correctly treats D86-H as stronger than the linear premise actually needed for (R), and correctly refuses to transfer a random conclusion onto EqualRate86.

## 2. Re-derived estimates

Fix a mixed character. Combine membership coefficients of each \(U_j\). Constant columns enter the intercept through totals in \(\mathbb Q(L,D,T)\). If both harmonic columns disappear, D applies. Otherwise let \(d\in\{1,2\}\) be the largest surviving harmonic index. Then \(G_d(m)\) dominates \(A_1,A_2,A_3\) by a positive power of \(\log m\), so a nonvanishing ordinary derivative is unnecessary.

The clock

~~~math
h=\lfloor\log_2(N/R^d)\rfloor,\qquad \beta=2^h R^d/N\in(1/2,1],\qquad R=H_N,
~~~

is the order-one dyadic clock with the extra factor \(R^{-d}\). Exact checks for \(1\le r\le 8\) and \(d\in\{1,2\}\) gave \(\beta\in(1/2,1]\), including the negative shift \(h=-1\) at \(N=3\), \(d=2\), and the near-endpoint value \(\beta=0.500085\) at \(N=3^7\), \(d=2\). Since \(R\sim\log N\), one has \(h=O(\log N)\). The discarded starts remain \(o(N)\), and \(W=MK\) complete blocks still fit in \((l,B]\) under D’s cuts \(l=B-2W\), \(u=B+W\).

Unscaled tails after a cut \(y\ge N\) are \(O(2^{-y}R^d/N)\) by \(H_{y+k}\le H_y+k\) and geometric summation. Scaled tails at \(u\) are \(O(2^{-W})\); scaled increments after \(l\) are \(O(2^{2W})\). Ordinary orders two and three, scaled by \(2^h\sim N/R^d\), cost \(O(2^{2W}/(N R^d))\) and may be dropped. Ordinary order one is retained in the constant term of \(P\). Linearization at the head through \(N-1\), with the phase at \(l\) kept exactly, costs \(O(2^{2W-N}R^d/N)=o(1)\). The true head is retained.

Integral comparison gives \(|H_m-R-\log(m/N)|\le 1/N\) for \(m\ge N\). Certified logarithm enclosures confirmed this at several pairs \((N,m)\). Replacing \(H_m\) and \(H_{m+1}\) by \(R+\log v\) and \(N/m\) by \(1/v\) therefore costs \(O((1+h+W)/N)\) in the relative prefactor. With \(m=B-1-2i\),

~~~math
b^n 2^{-m}G(m)=2^{1+2i}\frac32 a_d T(v)+O\Bigl(2^{1+2i}\frac{1+h+W}N\Bigr),
~~~

where \(T(v)=\beta 2^{\theta(v)}C_N(v)/v\) and \(C_N(v)=P(R+\log v)/(a_d R^d)\). The two leading-term writings agree. Independent polynomials \(z\), \(2z-3\), \(z^2\), \(z^2-z\), \(z^2+z\), \(z^2-2z+1\) and the mixed row \(5+z\) all met the note’s toy bound \(10\cdot 2^{1+2i}(1+|h|+W)/N\) at \(N=3^5\) and \(N=3^7\). The committed control \(P(z)=z^d-z^{d-1}\) reproduced shifts 8 and 4 and nine slots per degree. Dropping \(C_N\) on \(P(z)=z^2-z\) produced a window error about thirty times the error that keeps \(C_N\), matching the note’s warning that \(2^{2W}/R\) need not vanish.

On \([1,3]\), \(C_N=1+O(1/R)\) in a \(C^2\) norm for each fixed row, so eventually \(C_N>1/2\), \(T\in[1/12,8]\),

~~~math
(\log T)'=A\log 2-1/v+O(1/R),\qquad (\log T)''=1/v^2+O(1/R)\ge 1/18.
~~~

The \(1/v\) term is the same curvature D uses at order one. Period one makes a single fresh block sufficient. Witness labels must differ in the top harmonic coefficient; ordinary indicators may be included in the modal type, but they cannot replace that gap. D’s second-moment sampling, stride \(\lceil(3W+2)/\alpha\rceil\) and summable martingale bound then give one event for all finite restrictions, after a countable union over bases, rows and clocks. The realized pattern is inserted afterwards.

## 3. Seven-coordinate scope, independent sets, singular rows

For one nonempty proper set the five-factor domain is \(\mathbb R^5\). A character of

~~~math
(L,P^{\mathrm t},Z^{\mathrm t},P^{\mathrm a},Z^{\mathrm a},P^{\mathrm r},Z^{\mathrm r})
~~~

with nonzero coefficient on \(Z^r\) varies in the \(U_2\) factor. If that coefficient vanishes and the \(P^r\) coefficient does not, it varies in the \(U_1\) factor. The remaining five-character is constant only if it is the zero character, by E1-TA. An exhaustive check of all 78,124 nonzero integer characters in \(\{-2,\ldots,2\}^7\) found no surviving constant row. Repeating \(L\) in an eighth slot still gives a zero difference.

The same elimination works with seven separately chosen nonempty proper sets. The \(U_2\) membership column of \(S_7\) is nonconstant, and likewise for \(U_1\) and \(S_6\). After those coefficients vanish, the different-sets proof of E1-TA applies to \(S_1,\ldots,S_5\). Complementary pairs remain admissible as proper sets; they do not create a constant row unless the character itself is exceptional, for example \(P^r(S)+P^r(S^c)=\pi^2\).

Singular cases check as follows.

- The full set makes every membership column constant. No cancellation is claimed, and the seven-tuple equals \((\ln 2,\pi^2,\zeta(3),\pi^2,\zeta(3),\pi^2,\zeta(3))\).
- The empty set is excluded by the proper nonempty hypothesis.
- Opposite lower logarithmic terms, as in \(P(z)=z^2-z\), are exactly why \(C_N\) stays inside the phase.
- A surviving ordinary derivative is unnecessary once a harmonic column remains; if every harmonic column cancels, D’s derivative test returns.
- Early shells may have \(h<0\) or cuts outside \([N,3N)\). Those starts are discarded, as in D. Harmonic86 must allow the negative shift.
- At all labels the top gap disappears on every stream.

E2-A for (R) remains the constant-column criterion. E2-M for (R) follows from the linear premise: non-exceptional characters cancel, exceptional characters reproduce the orbit of \(\gamma\). One additive complementary pair therefore has joint orbit Haar times the law of \(\gamma\), and is jointly normal in base \(b\) if and only if \(\gamma\) is. That is the LS-38 shape, now for the rational weights. It forces no new statistic of \(\gamma\).

## 4. Prefix, schedules and the unchanged constants

README §6 already records the harmonic defect scale. If the first omitted slot is \(m\) and \(u=2^{-m}/m\), the \(U_j\) defect lies between \(u H_m^j\) and a constant times that quantity. Exact tails at \(m\in\{61,125,251,401\}\) satisfied those bounds, with defect/\(u H_m^j\) near 2. Hence

~~~math
J=\frac{m+\log_2 m-j\log_2 H_m}{\log_2 b}+O(1)
~~~

for \(j=0,1,2\). B1–B3 are magnitude comparisons and do not need the new cancellation. B4(ii) per-set finiteness for (R) does. Once the linear premise holds on a history, that finiteness follows, and a uniform onset along larger proper unions would still pass to the total. Head-oblivious transfer remains vacuous on the overlapping range of B3. Limits through cofinite subsums still supply no uniformity for the unchanged row.

The random law and Harmonic86 are distinct schedules. Harmonic86 keeps EqualRate86’s strings, codes, surrogate, permutation order and tie rule, adds a prefix bit, replaces the one-branch clock by the harmonic shift, and scores paired \(U_j\) sources of tag 2. Both branches enter one potential. Factorial denominators through \(3N\) preserve the cold cost \(N^{2+o(1)}\) phase visits per shell with polynomial bit cost per visit, in the numerical query index. No implementation, no stream equality with EqualRate86, LS-44 or LS-47, and no practical onset are claimed. For EqualRate86 itself the first missing implication is a centered prefix estimate for these harmonic tests on its actual history.

The unchanged totals remain open. The constant row has forecast modulus one. A mixed frequency would constrain only that combination. Finite prefixes, including the toy freezing table, establish finite facts only.

## 5. Hail evidence

Private mode-700 scratch on Hail, Linux 7.0.0-43-generic, Python 3.14.4. The independent checker was transferred over SSH, stripped of CR, and run in empty child directories under `python3 -I -B` and `python3 -I -B -O`. Both exited 0. The transcripts matched. Scratch was removed. SHA-256 of the checker `6fddd0dab7ae4ddeaa2bc4200318d3e8864102f0bdc13b3bc5096f63db150efa`; of the common transcript `e4c8cddb8ad39060fb2896a955e9f5cc358c2bfe77b1b21e767901b5502fd21f`. The run performed 606 exact checks and printed `OK`.

These checks cover clocks, harmonic comparison, freezing for independent polynomials, the committed nine-slot control, \(C_N\) and \(T\) ranges at \(N=3^7\), tail majorants, prefactor rank, the seven-character sample, defect bounds, the cost of dropping \(C_N\), and mixed ordinary-harmonic freezing. They do not prove the asymptotic mesh, the selector, or any digit law.

## 6. Minimal repairs

No estimate in §§1–3 of Harmonic.md failed on re-derivation. The following writeup repairs are the minimum needed before registration.

1. **R1.** State that the paired prefactors \(A_1,G_1,G_2,A_2,A_3\) are linearly independent, and that the identity domain is the product of the three ordinary affine factors with the two harmonic factors, sharing \(U_0=L\).
2. **R2.** Replace “a constant row on \(\mathbb R^5\)” by the five-factor elimination: nonzero \(U_2\) or \(U_1\) coefficients vary on those factors; the remaining five-character is E1-TA. Record the same elimination for seven independently chosen sets.
3. **R3.** Expand the appeal to D §4: give the eventual threshold for large \(|A|\), the \(O(1/R)\) perturbation of \((\log T)'\) and \((\log T)''\), and the discretization count with \(W\) in place of D’s window.
4. **R4.** Prove \(|H_m-H_N-\log(m/N)|\le 1/N\) for \(m\ge N\), or cite a standard integral comparison.
5. **R5.** Write the Harmonic86 tag-2 grammar, the exact comparison defining \(h\), including negative shifts, and the rule that the zero branch still eventually contains every fixed D description.

After R1–R5 the linear harmonic theorem may be registered as a paper proof on the random law and on Harmonic86. Keep EqualRate86 conditional for \(P^r\) and \(Z^r\). Keep D86-H open. Do not change BC-09, BC-12 or BC-22.

## Limitations

This challenge does not formalize the mesh in Lean, implement Harmonic86, or identify any two label streams. It does not extend the argument to polynomial tests in \(U_1,U_2\), to unmodified EqualRate86, or to the digits of the totals. Cross-model review is not independent human peer review.
