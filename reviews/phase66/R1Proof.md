# Phase 66 R1 — Unrestricted first repetitions of Euler’s number

**Standalone Lean proof on Hail.** The source is [R1.lean](R1.lean) and the direct check and axiom report are in [R1.log](README.md). All declarations are in `NormalityChecker.Phase66FirstRepeats`. This is a standalone verification against the archived Phase 65 mathematical inputs. No project build, integration receipt, or independent human peer review is claimed.

## Result

Write the fractional digits of *e* = exp(1) in an integer base *b* ≥ 2 as *d*₁, *d*₂, …. The word at offset *i* of length *n* starts with *d*ᵢ₊₁. Put *r*(*n*) equal to the least prefix length containing two equal length-*n* words at different offsets. The first offset may be zero, and copies may overlap. Write *E*(*X*,*K*) for the number of integers *n* in [1,*X*] with *r*(*n*) ≤ 2*n* + *K*.

For every even *b* ≥ 2 and natural *X*, put ℓ = ⌊log₂ *X*⌋ with ℓ = 0 at *X* = 0. Then

$$
E(X,0) \le (15+4\ell)\bigl(\ell+2+\lfloor\log_2(32b+128)\rfloor\bigr).
$$

In particular the second factor is ℓ + 9 in binary and ℓ + 10 in decimal. This is `euler_even_first_repeats_explicit` and its two numerical specializations. The requested existential-constant form is `euler_even_first_repeats`. It permits C = 15(2 + ⌊log₂(32*b* + 128)⌋). The coding argument counts *lengths*. A repeated length can have many witnesses.

The direct definition `badLengths b X K` uses a finite filter on [1,*X*] and the existential predicate `Witness b n j K`. The last argument of `badLengths` defaults to 0. In `has_repeat`, infinitely many offsets map into a type with *b*ⁿ elements, so the least second offset exists. The separate statements `repetition_le_iff` and `repetition_iff_bad` justify this definition using *r*(*n*) = *n* + `firstOffset hb n`.

## Proof

### A uniform word bound

Let *D*ₛ and *P*ₛ be the Euler Padé denominator and numerator in Phase 65. For *q* ≥ 1 with *q* ≤ 2ʰ, choose *t* ≥ 1 with *D*ₜ ≤ 4*q* < *D*ₜ₊₁. At *q* = 1 take *t* = 1. The Phase 65 growth lemmas give *t* ≤ *h* + 3 and *D*ₜ₊₁ ≤ (4*t* + 3)4*q*. Choose *p* nearest to *qe*. The determinant ±2 makes at least one integer *qP*ₛ − *pD*ₛ nonzero for *s* = *t*, *t* + 1. At either index, *q* |*D*ₛ *e* − *P*ₛ| < 2*q* / *D*ₛ₊₁ < 1/2. Hence

$$
1 < 2D_{t+1}\lVert qe\rVert \le (32h+120)q\lVert qe\rVert .
$$

Here the double bars denote distance to the nearest integer. This argument is `euler_pade_floor`. It uses no primitivity assumption and no classification of coincident fractions. Given a match of length *n* at *i* < *j*, put *q* = *b*ʲ − *b*ⁱ. Phase 65’s `wordAt_dist` gives *b*ⁿ ‖*qe*‖ < 1, and *q* ≤ *b*ʲ ≤ 2ᵇʲ. Thus `euler_match_bound` yields

$$
b^n < (32bj+120)b^j.
$$

With *Y* = *X* + *K* set

$$
H(b,Y)=\lfloor\log_2(32b+128)\rfloor+\lfloor\log_2Y\rfloor+2.
$$

Whenever 1 ≤ *j* ≤ *Y*, we have 32(*bj* + 4) ≤ (32*b* + 128)*Y* < 2ᴴ. In particular every match then has *n* < *j* + *H*. This choice of *H* covers both 16 and 32 in the Phase 65 cutoff tests.

### Align the later copies

Suppose the two matches have offsets (*i*, *j*) and (*i′*, *j* + Δ), lengths *n*, *m*, and both second offsets are ≤ *Y*. Assume 4Δ ≤ *j*, 4*K* ≤ *j*, 8*H* ≤ *j*, 10*i* ≤ *j*, 10*i′* ≤ *j* + Δ, *j* ≤ *n* + *K*, *j* + Δ ≤ *m* + *K*. Dropping Δ letters from the first match and cutting both matches to the shorter available length gives equal words at offsets *i* + Δ and *i′* of length

$$
u=\min(n-\Delta,m)\ge j-K-\Delta\ge j/2.
$$

If those offsets differ, the word bound gives *u* < max(*i* + Δ, *i′*) + *H* ≤ *j*/2, a contradiction. Thus *i′* = *i* + Δ. This proves `same_lag` directly on the words. It avoids any subtraction of signed near-integer approximations. The hypotheses hold for second offsets in [*T*,5*T*/4) when *T* ≥ max(4*K*,8*H*) and the two starts satisfy the tenth bounds.

Using the first Δ letters from the earlier match and all *m* letters of the later one gives a match of length Δ + *m* at (*i*, *j*). Lemma `match_overlap` proves this by quotient and remainder of the encoded words. It only needs Δ ≤ *n*. Hence both lengths lie in [*j* − *K*, *j* + *H*) and Δ + *m* < *j* + *H*. No maximal common prefix or non-overlap hypothesis enters.

### A count without multiplicity

Take *N* such that whenever *j* ≥ *N*, *i* < *j* and 32(*bj* + 4) < 2ⁱ, a match of length *j* − *K* is impossible. This hypothesis is `TailCut b N K`. For a qualifying witness with *j* ≥ *N*, the common word can be truncated to *j* − *K*. Thus *i* < *H*. Set

$$
B=\max(N,10H)+H+4K,\qquad
U(b,N,X,K)=B+4(1+\lfloor\log_2Y\rfloor)(H+K).
$$

Lengths below *B* cost at most *B*, including all bounded exceptional second offsets. At length *n* ≥ *B*, the strict word bound forces *j* ≥ max(*N*,10*H*,4*K*). Hence 10*i* ≤ *j*.

Choose one qualifying short-start witness per remaining length. Code the length by the triple

$$
k=\lfloor\log_2j\rfloor,\qquad a=\lfloor4j/2^k\rfloor,\qquad n\bmod(H+K).
$$

Here *a* is one of 4, 5, 6, 7. If two codes have equal first two coordinates, their second offsets have ratio at most 5/4. The preceding proof puts their lengths at distance strictly less than *H* + *K*. Equality of residues now forces equality of lengths. This proves the bound *U* by injection in `count_by_scale` and `badLengths_card_of_tail`.

In every even base choose *N* = 16 at *K* = 0. The Phase 65 target-9 chord with *J* = 4, *w* = 1 and index bound *bj* + 3 applies since *D*₅ = 18089 ≤ 2¹⁵ ≤ (*b* − 1)*b*ʲ⁻¹. The target-9 threshold 16(*bj* + 4) is even weaker than required. This is `even_tail_16`. Now 10*H* ≥ 16 and *B* = 11*H*, giving the displayed bound.

The same proof gives **unrestricted positive allowances** with explicit bounds *U*.

| Base | K | N | Formal declaration |
|---|---:|---:|---|
| 2 | 2 | 2192 | `euler_binary_allowance_two` |
| 4 | 1 | 76 | `euler_quaternary_allowance_one` |
| 6 | 1 | 330 | `euler_senary_allowance_one` |

These use the Phase 65 finite cuts for the corresponding bases. The comparison 2ⁱ ≤ 4ⁱ handles the base-4 threshold. The Lean theorems `binary_tail`, `quaternary_tail`, and `senary_tail` can be passed directly to `density_one_of_tail`. For any fixed cutoff, the proof bounds the exceptional proportion by 176 *L*² / 2ᴸ eventually, for *L* = ⌊log₂(*X* + *K*)⌋. Thus the proportion of lengths with *r*(*n*) > 2*n* + *K* tends to one. The unconditional even-base form is `euler_even_first_repeats_density_one`.

### A stronger spacing law

Assume `TailCut b N K`. Let *j* ≥ *N* witness a qualifying length *n*. Suppose *j′* > *j* is the **least** second offset for a qualifying length *m*. With *H′* = *H*(*b*,*j′*), we have

$$
3j < 2j' + 2H' + K.
$$

Indeed the reverse inequality, with Δ = *j′* − *j*, would imply *j* − *K* − Δ ≥ Δ + 2*H′*. Both initial offsets are below *H′*. Aligning the later copies as above forces a common lag. Concatenation then gives a match of length Δ + *m* at second offset *j*, contradicting minimality at *m*. The finite statement is `first_offset_gap`, specialized in `euler_even_first_offset_gap`. As a paper consequence, if the increasing sequence of distinct first offsets of exceptional lengths is infinite, its successive ratios have lower limit at least 3/2. Several exceptional lengths can share the same first offset.

### A smaller leading coefficient

**Lean-supported paper proof.** Fix any of the established triples (*b*,*N*,*K*) above, or more generally assume `TailCut b N K`. For *X* ≥ 2 set *Y* = *X* + *K* and *a* = 2*H*(*b*,*Y*) + *K*. Subtracting this one common quantity from every qualifying first offset gives the following **Lean-checked** inequality for max(*a*,*N*) ≤ *j* < *j′* ≤ *Y* by `first_offset_geometric`.

$$
3(j-a)<2(j'-a).
$$

The remaining summation is a paper deduction. All lengths with first offset below max(2*a*,*N*) contribute at most max(2*a*,*N*) + *H*, by the word bound. Order the remaining distinct first offsets decreasingly as *j*₀ > *j*₁ > …. Then

$$
1\le j_u-a\le Y(2/3)^u,\qquad j_u\le 2Y(2/3)^u.
$$

Consequently *u* ≤ *M* = ⌊ln *Y* / ln(3/2)⌋. The admissible lengths at *j*ᵤ satisfy *n* ≥ *j*ᵤ − *K* and *n* < *j*ᵤ + logᵦ(32*bj*ᵤ + 120). Their count is at most

$$
K+1+\frac{\ln(2(32b+120))}{\ln b}+\frac{\ln Y-u\ln(3/2)}{\ln b}.
$$

This upper bound is positive through *M*, so we can sum it from 0 to *M* even if fewer offsets occur. The last term sums to (*M* + 1)(ln *Y* − *M* ln(3/2)/2) / ln *b*. With fixed *b*, *N*, *K* this gives

$$
E(X,K)\le \frac{(\ln X)^2}{2\ln b\,\ln(3/2)} + O_{b,N,K}(\ln X).
$$

For *K* = 0 in every even base, this improves the leading coefficient in the explicit bound. No matching lower bound is asserted.

### Interface to general-base work

For arbitrary *b* ≥ 2, *K*, *X*, `shortLengths_card` controls **all** lengths admitting at least one witness with 10*i* ≤ *j* by *U*(*b*,0,*X*,*K*). For each natural *s* let *A*ₛ be the cardinality of `largeEndpoints b (X+K) s`. These are second offsets 1 ≤ *j* ≤ *X* + *K* admitting *i* < *j* with 10*i* > *j* and equality of the words of length max(*j* − *s*,0). The separate Lean result `exact_shortfall_bound` is unconditional.

$$
E(X,K)\le U(b,0,X,K)+H(b,X+K)A_0+\sum_{s=1}^K A_s.
$$

Indeed a large-start match with *n* ≥ *j* has *n* = *j* + *v* with 0 ≤ *v* < *H*. At positive shortfall *s* = *j* − *n* each endpoint contributes at most its single length *j* − *s*. The proof uses finite unions and images, so multiple representations never lead to an undercount. For *j* ≥ 100 the large-start condition implies *i* ≥ √*j*. This last observation connects the exact Lean interface to Appendix A4’s proposed endpoint estimates.

**Residual obligations.** There is no unresolved premise in the even-base *K* = 0 theorem, its density statement, or the three positive-allowance cases above. For the remaining bases and allowances, the residual arithmetic problem for the Appendix A approach is to bound these endpoint counts uniformly in *s*. For example, for *X* ≥ 2 and 0 ≤ *K* ≤ logᵦ *X*, the proposed bound

$$
A_s\ll_b b^s(s+1)(1+\log^*(2X))+\log(2X)
$$

would suffice by the finite geometric sum. This file imports no such estimate and makes no claim about its proof. It also leaves eventual exclusion at every length, a little-*o*(log² *X*) count, unrestricted decimal *K* = 1, an improvement of the digit-change exponent and named-digit recurrence open. No permanent benchmark is changed.

### Literal runs and finite checks

If positions *t* + 1 through *t* + *g* are constant with *g* ≥ 2, the copies at offsets *t* and *t* + 1 agree for *g* − 1 digits. Hence *r*(*g* − 1) ≤ *t* + *g*, and each integer *n* from *t* + 1 through *g* − 1 has *r*(*n*) ≤ 2*n*. These are `euler_run_repetition` and `euler_run_bad_interval`. The interval is empty if *g* ≤ *t* + 1. In particular this mechanism alone cannot control runs shorter than that threshold.

* `binary_four` gives *r*₂(4) = 7. The prefix 1011011 has 1011 at offsets 0 and 3, with no repeated four-letter word by offset 2.
* `decimal_four` gives the exact match length 4 at offsets 1 and 5. The two 1828 blocks are followed by 1 and 4.
* `decimal_thousand` gives an image of cardinality 982 on offsets 19 through 1000, i.e. positions 20 through 1001. Here 32 × 10004 = 320128 < 524288 = 2¹⁹, and 1000 − 19 + 1 = 982.

These are finite kernel checks of indexing. They play no role in proving the asymptotic count.

## Reproduction and attribution

Windows source at the Phase 65 receipt `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd` differs from Hail’s `3d6cdd17fec4052534dc342a7fe4e061d44367da` only in the checkpoint and verification notes. The frozen mathematical tree is `6b0dec6c28d6caa043b6a0bcb71553fdcfe98ccd`. From the standalone review directory run

```powershell
scp R1.lean hail:scratch/R1.lean
ssh hail "cd ~/phase38-full-gate && ~/.elan/bin/lake env lean scratch/R1.lean"
```

The source imports existing Phase 65 and earlier modules. It uses private helper lemmas via `import all`, as in Phase 65. For integration, copy the proposed module under the project namespace, move the final axiom commands into the project audit as appropriate, and perform the project-wide build and receipt separately. No repository or gate file was edited here.

The dispatch’s Appendix A and the Phase 65 E2 and E1–E2 notes (Astra) supplied the proposed small-start argument. The Phase 65 E2–E3 note (Neon) supplied the context for the separate large-offset problem. This R1 implementation by Codex (GPT-6.3 Astra) uses a direct word-alignment proof, injective length coding, explicit constants, and a first-offset gap inequality. The first-return convention is the Bugeaud–Kim convention specified in the dispatch. No priority claim is made. Cross-model review is not independent human peer review.
