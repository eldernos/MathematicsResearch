# Phase 86 C · Independent review of LS-44 polynomial separation

**Verdict: ACCEPT WITH REVISIONS.** The zero-background LS-44 selector does support an a priori lower bound for a nonzero integer polynomial in finitely many class sums, by degree descent and one full Fourier average. The argument spends no enclosure of the value being separated. Two written implications are false as printed and must be repaired before the uniform exponent is treated as proved: the unary template length charged to LS-44, and the intermediate remainder comparison in the ln 2 coefficient bound. After those repairs the same recursion remains primitive recursive. The linear instance in §5, the finite 1/*W*<sub>0</sub> prefix, and the isolated checker all survive. Nothing here decides digits of unchanged ln 2, ln 3, π, π² or ζ(3), and no benchmark status changes.

| Item | Value |
| --- | --- |
| Reviewed commit | `bb2e15c87e42a8b4333e76c8505af31daf4e732f` (tree `a68483b84972a1704fc69a9e6454c03b2a8250b5`) |
| Separation identity | Directory tree `18827eb169460c0947d5c9a8863dcd98d130fcd8`, identical to `890b004a6879e80ba8224e41dacbca3d5e2555c8` |
| Builder commits on this branch | `0b67a4477803fa6563698dd10d48645466442733`, `97fb279d95f580856269c115cfb5b9875f09cdb3` |
| Dispatch base | `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41` |
| Reviewed files | [README.md](../../notes/phase86/Separation/README.md) · [Log.md](../../notes/phase86/Separation/Log.md) · [Interface.md](../../notes/phase86/Separation/Interface.md) · [checker.py](../../notes/phase86/Separation/checker.py) · [expected_output.txt](../../notes/phase86/Separation/expected_output.txt) |
| Instructions | [AGENTS.md](../../AGENTS.md) · [dispatch C1–C3](../../docs/phase86-dispatch.md#c--from-symbolic-nonvanishing-to-a-precision-bound) |
| Compared with | [LS-44](../../notes/phase85/Efficient/README.md) · [LS-49](../../notes/phase85/Field/README.md) · [LS-39 encoding](../../notes/phase84/Computable/README.md#2-a-finite-score-and-one-algorithm) |
| Write scope | This file only |

This is a fresh mathematical review. A previous challenge of the same Separation tree stopped without a report. `890b004a` is not an ancestor of the reviewed commit; the merge-base is the dispatch `17e08383`. Blob identity is nevertheless exact:

| File | Blob |
| --- | --- |
| Interface.md | `57aed50bb218f7959102ae6ac771e3171f451e1f` |
| Log.md | `b6cc6808214a410a9acdcd107d854c2ed47c919f` |
| README.md | `7511f698f4fc7e826efb9d5d1cac5dfd10d60f7e` |
| checker.py | `b1c98361bc0a0ccd72fca5eadfe16b9a9383f10d` |
| expected_output.txt | `fb726554a90a60715d4fd66615d72f2da5c18d5f` |

Cross-model review is not independent human peer review. Finite computations establish only the finite facts they print. I did not rebuild Lean, and I did not rerun the LS-44 selector.

## 0. Challenge table

| Obligation | Verdict | Evidence |
| --- | --- | --- |
| C1 · encoding, clearing, baseline exhaustion | Pass, with the unary repair in §2 | Paper reconstruction |
| C1 · uniform lower bound over the rationals | Pass after the template-length repair | Degree descent plus LS-44 §§1–6 |
| C1 · coefficients in ℚ(ln 2) | Pass after the Log.md remainder repair | Separate coefficient-field argument |
| C2 · full average cutoff, centered versus uncentered | Pass | LS-44 §§3, 5 and 6, reconstructed below |
| C2 · noncircular separation | Pass | Derivative gap from degree *D*−1; no search on *P*(*W*) |
| C2 · degree and height recurrence | Pass | Height *H*′ = 2*A d D H*; identity chart *D H* |
| C2 · affine chart and span witness | Pass on the stated finite span hypothesis | Spare zero column for leaf tuples |
| C3 · evaluation, quotients, radix boundaries | Pass as a sufficient precision, after the same length repair | Gradient enclosure and run exclusion |
| Controls and quantified scope | Pass as finite or formal tests | Checker plus independent arithmetic |
| Isolated Hail replay, both Python modes | Pass | 608 LF bytes, matching hashes |
| Original constants, Lean, practical extraction, benchmark change | Not claimed | Note §§0 and 5 |

## 1. Actual LS-44 hypotheses

The note freezes the zero-background selector of [LS-44 §§1–3](../../notes/phase85/Efficient/README.md). That algorithm tests, at stage *r*, every base 2 ≤ *b* ≤ *r*, every frequency 1 ≤ |*h*| ≤ *r*, every dimension 1 ≤ *d* ≤ *K*, and every column of height at most *K*, with *K* = max(3, ⌊*r*<sup>1/3</sup>⌋) and *w* = ⌊*K*/3⌋. Templates are the first coordinate, then the first *r*−1 binary strings in length-lexicographic order. A successful string is two integer polynomials in (*z*, *x*<sub>1</sub>, …, *x*<sub>*d*</sub>) and a natural cutoff *j*, all in unary, and must be consumed exactly. The restoration in §§5–6 needs a rational slope gap |∇*f*(*X*) · (*v*<sub>*u*</sub> − *v*<sub>*v*</sub>)| ≥ *η* at the already selected point, two labels below the current width, and no conditioning of the completion law on that gap.

The separation test uses *b* = 2, *h* = 1, denominator 1, cutoff *j* = 0, and *f* = *P*. For *j* = 0 one has *a* = 1 and *g*<sub>1</sub>(1) = 1, so the regularized template is exactly the polynomial. The onset takes *r*<sub>0</sub> ≥ *K*<sub>0</sub><sup>3</sup> with *K*<sub>0</sub> ≥ max(6, *d*, *A*, 3(1+*J*)), hence *K* ≥ *d*, *A*, *w* > *J*, and *r* ≥ 216. The slope comparison 6*T F*<sup>2</sup> 3<sup>−*N*</sup>/*N* ≤ 1/(2*Y*) holds because *N* = 3<sup>*r*</sup> is larger than *K*<sub>0</sub> ≥ 12*T F*<sup>2</sup> *Y*. Columns may be chosen after the partition, including noncomputably, which LS-44 allows. The note correctly refuses to import LS-44 §7 as a numerical gap: qualitative independence would not give *B*(*d*,*D*,*H*,*I*).

The remaining LS-44 input is the full-prefix restoration, not the centered 2/*r* bound alone. Small centered sums are compatible with every original phase equalling 1. The real-frequency mesh of §5 is required even at base 2.

## 2. Full average cutoff

The displayed constants match LS-44 with *δ* = 1/(4*Y*), *C* = 9+8*Y*, *D*<sub>\*</sub> = max(1, 2*F G*) and *F* = *d A*. The shell cost

```math
\frac2r+\frac{10r}N+(1080D_*+100+15\sqrt{5U})K^{-1/8}+5\sqrt{(2A+1)^d/w}+40\bigl(3^{-N}+9GF\,3^{-K}+27TF^2\,3^{-N}9^K/N\bigr)
```

is the LS-44 §6 majorant after replacing *e*<sub>*r*</sub> by 2/*r* and *O*<sub>*r*</sub>/*N* by 10*r*/*N*. The comparisons *N* ≥ *r*<sup>2</sup>, *w* ≥ *K*/5, 9<sup>*K*</sup> ≤ *N*, 3<sup>−*K*</sup> ≤ 1/*K* and √(5*U*) ≤ 5*U* are valid for *r* ≥ *r*<sub>0</sub>. The resulting *Z K*<sup>−1/8</sup> ≤ 1/(4*b g*) uses *K*<sub>0</sub> ≥ (4*b g Z*)<sup>8</sup>.

The conversion from shells to the average over 0 ≤ *n* < *M* also matches LS-44 §6. At most 2 · 3<sup>*r*<sub>0</sub></sup> starts precede the tested shells, including *n* = 0. For *b* = 2 one has *α* = log<sub>3</sub> 2 > 1/2, and the first tested start is at least 3<sup>*r*<sub>0</sub></sup>/*α* < 2 · 3<sup>*r*<sub>0</sub></sup>. The sum of tested scales through the last partial shell is at most 3*α M*/2. With *M* = 4*g* 3<sup>*r*<sub>0</sub></sup> and *α* < *b*, the early mass is 1/(2*g*) and the remaining mass is strictly less than 3/(8*g*), hence the full average has modulus at most 1/*g*. For the recursion one takes *g* = 4, so the target is 1/4.

If |*P*| ≤ 2<sup>−*M*−2</sup>, every shift *n* ≤ *M*−1 has |2<sup>*n*</sup> *P*| ≤ 1/8, hence real part at least cos(*π*/4) > 1/2. The average then has modulus greater than 1/2, contradicting the cutoff. Therefore |*P*| > 2<sup>−*M*−2</sup>, which is the claimed lower bound 2<sup>−(*M*+2)</sup>. The choice of *M* uses the previous derivative gap, the derivative bounds of *P*, and the template length. It does not use |*P*(*W*)|.

## 3. Affine chart, recurrence and noncircularity

After the finite span hypothesis on labels 0, …, *J*, greedy elimination produces independent differences *v*<sub>*i*</sub> − *v*<sub>*a*</sub>. The restriction *R*(*z*,*t*) = *P*(*z*, *z v*<sub>*a*</sub> + *U*<sub>0</sub> *t*) is an integer calculation. The one-norm bounds ‖*R*‖<sub>1</sub> ≤ *S*(2(*d*+1)*A*)<sup>*D*</sup> and ‖*R*(*z*,0)‖<sub>1</sub> ≤ *S A*<sup>*D*</sup> follow by substituting linear forms of one-norm at most 2*A*(*d*+1). No inverse matrix enters the lower bound.

If *R* vanishes identically, the original value is zero on the chart. If *R* is independent of *t*, the value is a polynomial in ln 2, handled by [Log.md](../../notes/phase86/Separation/Log.md) in mode one, or by a nonzero integer in mode zero. Otherwise some partial ∂<sub>*t*<sub>*k*</sub></sub> *R* is a nonzero polynomial of degree at most *D*−1. Each coefficient of the lifted derivative (*v*<sub>*i*</sub> − *v*<sub>*a*</sub>) · ∇*P* is a sum of at most *d* terms of size at most 2*A D H*, so height *H*′ = 2*A d D H* is valid. The identity chart may use *D H*. Induction supplies |∂<sub>*t*<sub>*k*</sub></sub> *R*| ≥ 2<sup>−*E*(*D*−1,*H*′)</sup> at the selected point. In characteristic zero a nonzero polynomial partial is the correct witness; the argument never asks whether a derivative happens to vanish at the point.

For distinct leaves one takes unit columns, a spare zero column at *I*+1, and *J* = *I*+1. The differences span ℝ<sup>*d*</sup> even when label 0 is selected. A nonzero *P* then has nonzero restriction. The abstract quantifiers match this specialization. The note correctly records the failure modes: a late singleton column, an uncertified infinite span, and the constant row *X* = ln 2.

This is noncircular. LS-49 obtains a preliminary precision by doubling until an enclosure excludes zero. Here the Fourier test is chosen from *d*, *D*, *H*, *I* and the previous degree. Formal vanishing of *R* is a symbolic test. The derivative gap is an inductive lower bound, not an interval search on *P*.

## 4. Coefficient field and Log.md

Clearing a ℚ(ln 2) expression by the product *C*(*z*) of denominator polynomials, then paying bit-length of ‖*C*‖<sub>1</sub>, is valid because |*C*(ln 2)| ≤ ‖*C*‖<sub>1</sub> and ln 2 ∈ (0,1). A formally nonzero denominator remains nonzero at ln 2 once every nonzero integer polynomial in ln 2 has the bound of Log.md. Mode one therefore reduces a constant restriction to that univariate estimate. The all-label row still gives ln 2 and no derivative gap.

Log.md is a separate Hermite argument and was reviewed as such. The root bound |*α*<sub>*i*</sub>| ≤ 1+*H*, the expansion of ∏ (2*e*<sup>−*α*<sub>*i*</sub></sup> − 1), and the oddness of *c*<sub>0</sub> are correct, including zero roots and repeated roots. The auxiliary 2*e*<sup>−*α*</sup> − 1 is the right choice for that parity. The integer *p* = 1+2*t* |*s A*(0)*c*<sub>0</sub>| is coprime to *s A*(0)*c*<sub>0</sub> and may be composite. The congruence fixtures use composite orders 9 and 25, which is the right control. Integrality of the weighted derivative sum follows from symmetry in the scaled roots and from *p* dividing *j*!/(*p*−1)! for *j* ≥ *p*. The analytic identity *e*<sup>*γ*</sup> *F*(0) − *F*(*γ*) = ∫ *e*<sup>*γ*−*x*</sup> *f*(*x*) *dx* is the standard consequence of *F*′ − *F* = −*f*.

The remainder writeup is not correct as printed. From (*p*−1)! ≥ *h*<sup>*h*</sup> ≥ (4*C V*<sup>2</sup>)<sup>*h*</sup> and 2*h* = *p*−1 one obtains error at most *C V* / 4<sup>*h*</sup>, not *C V*/(4*C*)<sup>*h*</sup>. The next sentence then asks for 4<sup>*h*</sup> > 2*V*, whereas *C V*/4<sup>*h*</sup> < 1/2 needs 4<sup>*h*</sup> > 2*C V*. Both slips are absorbed by the crude choice *h* ≥ *t* = 4*C V*<sup>2</sup>, so the displayed exponent ℒ(*D*,*H*) remains large enough. The comparison |2*e*<sup>−*α*</sup> − 1| ≤ 3<sup>*R*+1</sup> |ln 2 − *α*| holds on the segment from ln 2 to a root, including non-real roots, because |*e*<sup>−*x*</sup>| ≤ 3<sup>1+*H*</sup> and 2 · 3<sup>1+*H*</sup> ≤ 3<sup>*R*+1</sup> for *D*,*H* ≥ 1. Constant polynomials are separate and have absolute value at least 1.

Repair: rewrite the remainder chain with *C V*/4<sup>*h*</sup> and 4<sup>*h*</sup> > 2*C V*. No change to ℒ(*D*,*H*) is required.

## 5. Boundary precision

The enclosure formulae in §4 are consistent. Leaves in [0,1] and the gradient bound *C* = max(1, *D S*) give polynomial error at most *C* 2<sup>−*p*</sup>. The choice *p* = *t* + 2*β* + bit-length(2*C*(1+*S*)) yields |*Q̂*| ≥ *δ*/2 and quotient error strictly less than 2<sup>−*t*</sup>. For 1/*W*<sub>0</sub> one has *W*<sub>0</sub> ≥ 2/3, so *β* = 1 is available without the recursive exponent. The printed *p* = 48 and ⌊10<sup>10</sup>/*W*<sub>0</sub>⌋ = 14426950408 are finite prefix facts: every odd slot through 50 still has label 0.

A nearest integer *k* to *u x* produces a formally nonzero polynomial *u P* − *k Q* of height at most (*u*+*K*)*H* whenever *x* is irrational. The distance bound 2<sup>−*β*′</sup>/(*u S*) is the corresponding separation divided by *u* |*Q*|. Rational outputs use exact division. Values in ℚ(ln 2) ∖ ℚ remain `OPEN_F` for normality.

For a nonconstant quotient the numerator *R*<sub>*i*</sub> = *Q* ∂<sub>*i*</sub> *P* − *P* ∂<sub>*i*</sub> *Q* has degree at most 2*D* and one-norm at most 2*D S*<sup>2</sup>. The cutoff *j* = *β*+1 makes the LS-44 regularization agree with *P*/*Q* on |*Q*| ≥ *δ*. The directional gap against the spare zero column is at least 2<sup>−*ρ*</sup>/*S*<sup>2</sup>. The run argument is correct: *h* = ⌈*ε n*⌉ ≥ 8, the *h*−2 shifts *n*, …, *n*+*h*−3 lie in a 1/8-arc, the real sum exceeds *h*/4, and the difference of two full averages is at most (2*n*+*h*)/*g* ≤ 3*h*/16 because *g* = ⌈16/*ε*⌉. This is a sufficient onset, not a first-digit theorem. The inherited *n*<sup>7+*o*(1)</sup> evaluation cost is the LS-44 leaf cost for a fixed expression, not a uniform cost in tree size.

Finite reassignment is correctly limited to a rational translation after the run. The seed (−32, 30, 2)/1215 is the exact change from moving slots 1, 3 and 5. A later recomputation of forecasts is a different algorithm.

## 6. Template length: the failed written implication

LS-44 and LS-39 encode a natural *k* as 1<sup>*k*</sup>0, a signed coefficient by the natural 2*k* or −2*k*−1, and a polynomial by a unary term count followed by signed coefficients and *d*+1 unary exponents. The worst-case length of one polynomial of dimension *d*, degree at most *D* and height at most *H* is therefore

```math
L(d,D,H)=(m+1)+m\bigl((2H+1)+(d+1)(D+1)\bigr),\qquad m=(D+1)^{d+1}.
```

The constant polynomial 1 has length *d*+6. The note instead sets *c* = 1+*m*(2*H*+*D*+*d*+3) and claims that a polynomial occupies at most *c* internal bits, with two polynomials and cutoff *j* occupying at most 2*c*+*j*+1 bits. That comparison is false. The deficit in *c* against *L*(*d*,*D*,*H*) is exactly *m d D*. For the §5 instance *d* = *D* = *H* = 1 one has *c* = 29 and *L* = 33. The doubled budget 2*c*+1 = 59 still exceeds the true polynomial template length 41, so that instance is unharmed. Already at *d* = *D* = *H* = 1, a two-polynomial template with *j* = 2 has true length 69 against the claimed 61. At *d* = *D* = 5, *H* = 1, a polynomial-and-unit template has true length 1 866 253 against the claimed 1 399 683.

The checker recomputes the claimed *c* and never encodes a polynomial in LS-44 syntax, so the finite replay cannot see this error.

The printed onset is nevertheless large enough in the ranges reconstructed here. For degree 1, *m* = 2<sup>*d*+1</sup> and

```math
2c+1-\bigl(L(d,1,H)+(d+6)+1\bigr)=m(2H+4)-d-5\ge0
```

for every *d*,*H* ≥ 1, so the doubled claimed length still covers the true degree-1 template. For degree at least 2, the previous stage already forces *Y* = 2<sup>*E*(*D*−1,*H*′)</sup> with *E*(*D*−1,*H*′) at least 16 · 3<sup>216</sup>, hence *K*<sub>0</sub><sup>3</sup> larger than 2 to a power far above any unary length arising from moderate (*d*,*D*,*H*). Large dimension inflates the degree-1 encoding, which inflates the later mesh. Large unary height likewise inflates the degree-1 mesh through *S* = *m H*. I found no parameter choice in which the printed *r*<sub>0</sub> falls below the true LS-44 template onset. That reconstruction supports the printed exponents as upper bounds. It does not repair the proof text: §2 still asserts a false length, and §4 reuses 2*c*+*j*+1 for regularized quotients.

Repair: replace *c* by the true unary length *L*(*d*,*D*,*H*), set the polynomial template length to *L*(*d*,*D*,*H*)+(*d*+6)+1, and set a two-polynomial length to *L*(*d*,*D*,*H*<sub>*P*</sub>)+*L*(*d*,*D*,*H*<sub>*Q*</sub>)+*j*+1. Then recompute *r*<sub>0</sub> from the corrected length. Add a checker control that builds one LS-44 string and compares its length with the charged *ℓ*.

## 7. Controls, births and quantified claims

Independent arithmetic confirmed the printed cutoff constants *c* = 29, *ℓ* = 59, *U* = 289380 and *Z* = 21718127, the seed deltas, the run inequality for 8 ≤ *h* ≤ 2048, and the two Log.md congruences. The birth scale *N* = 3<sup>(3(*i*+1))<sup>3</sup></sup> matches LS-44. The comparison 3*N*/2 < −log<sub>2</sub> *W*<sub>*i*</sub> < 3(*N*+2*w*) holds at those births: the upper bound uses 3 > 2<sup>3/2</sup> and the factor *N* in *a*<sub>*N*</sub>, and the lower bound uses *m* < 2<sup>*m*</sup> and log<sub>2</sub> 3 < 2. The post-selected truncations *W*<sub>0</sub> − *k*/2<sup>*p*</sup> correctly show that height cannot be dropped.

The formal controls distinguish a pole, an identically zero expansion, cancellation to a rational, a constant of ℚ(ln 2), and a leaf-dependent value. Complementary indicators give the chart (*z*−*t*, *t*). These tests do not simulate an adaptive LS-44 decision after stage 216.

The note’s scope statements are accurate. The bound is enormous, including in the linear example, and lies far beyond a birth-time estimate. There is no speedup claim, no Lean verification, no priority claim and no original-digit conclusion. Qualitative nonvanishing is correctly refused as a substitute for *B*. Conditioning the completion law on a derivative gap is correctly refused. A theorem about every proper union is not claimed.

## 8. Isolated Hail replay

The working tree on this Windows host stores the checker files with CRLF. The git blobs are LF and match the hashes printed in the note. I extracted those blobs and copied them over private SSH into a temporary directory on Hail, then deleted the directory. Python 3.14.4 ran both modes from that directory.

```sh
python3 -I -B checker.py >plain
python3 -I -B -O checker.py >opt
cmp plain opt
cmp plain expected_output.txt
sha256sum checker.py plain opt expected_output.txt
```

Both processes exited 0. The outputs were byte-identical to each other and to the expected file: 608 LF bytes, SHA-256 `d21c0a85c5cb8e875ab52b4d7fdc754e77d5c0c747c5888c45ecfb56a4fc2615`. The checker SHA-256 was `bad589db7d54e26182f2d46bf66b14d0406808443367cb131e557d45838c958e`. The checker uses `require` rather than `assert`, so `-O` is not a silent weakening. These runs certify only the printed finite controls.

## 9. Required repairs

1. Replace the internal length *c* by the LS-44 unary length in §6, and charge every template, including §4 regularizations, by that length. Recheck *r*<sub>0</sub> and the §5 instance after the change.
2. Correct the Log.md remainder comparison to *C V*/4<sup>*h*</sup> < 1/2 with 4<sup>*h*</sup> > 2*C V*.
3. Extend the checker so that at least one LS-44 unary encoding is measured, and so that the §5 length test uses the true template length rather than the claimed *c*.

Optional clarifications: write *K* = max(3, ⌊*r*<sup>1/3</sup>⌋) as in LS-44; record that the §5 instance remains valid because 59 > 41 and because the mesh term dominates 2<sup>60</sup>.

## 10. Limitations

I relied on the written LS-44 paper proof in [Efficient §§1–6](../../notes/phase85/Efficient/README.md) and on the earlier A reviews of that selector. I did not re-derive the moving-block mesh from scratch beyond checking that the imported constants and the full-prefix conversion match. I did not run the selector, extract digits of a constructed normal value, or certify any asymptotic onset by computation. The reconstructed claim that the printed *r*<sub>0</sub> still dominates the true unary onset is a review argument, not a substitute for the length repair. Cross-model review is not independent human peer review.
