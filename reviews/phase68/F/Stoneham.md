# F2 · Stoneham product BC-50: exact integer-plateau residues

> [Primary](Primary.md) now identifies the unit factor for F2-6. The initial empty prefix is excluded throughout. The observed cutoff $3^{121}$ refers to $8\le n<3^{121}$ only. No unbounded exclusion is claimed. See [the decision ledger](../Claims.md).

**Phase 68 · Workstream F · 2026-12-13 · research sub-agent (Claude Opus 5.5)**
Brief: ../Brief.md (archived separately) §§1–3, 10 (F2), 11–12. Script: [stoneham.py](stoneham.py).
Input pin: `2637db3b8255e4ab45e32ef093d5310ae35d345d` (`research/phase-67-recurring-digits`). At intake, `main` had no later commits touching `docs/benchmarks/classical-constants.toml` or `notes/phase17/mixed-product-orbits.md`.

## Verdict

**BC-50 status does not change.** I did not remove the slack 2.85·10⁻⁴⁵ in D⁺ ≤ 4/11 + 2.85·10⁻⁴⁵, and I found no positive lower bound for D⁺ and no proof of convergence. The brief lists three main successes. This work reaches none of them.

What the work adds:

1. **An exact, separated test for an integer primary plateau (Paper proof, checked exactly).** The primary plateau of shell (*K*, *L*) is integral if and only if 3^*K* divides *W*_*L* + 2 and 5^*L* divides *U*_*K* + 4. Here *U*_*K* and *W*_*L* are the integer numerators of the partial sums of the two Stoneham factors. The test also gives the exact reduced denominator of every primary plateau.
2. **A one-place sufficient condition for zero slack (Paper proof conditional on Phase 17 D3 and the Phase 16 certificate as stated at the pin).** It is enough that *v*₅(*U*_*K* + 4) < ⌊0.6826 *K*⌋ for all large *K*. Alternatively, *v*₃(*W*_*L* + 2) < ⌊1.4649 *L*⌋ for all large *L* suffices. Either one gives *C*₀ ≤ 4/11 and therefore D⁺(*x*) ≤ 4/11 exactly. The condition needs no uniformity over shapes or offsets, and it uses only one of the two primes.
3. **Finite certificates (exact integers).**
   - No integer prefix exists for any shape at any *n* < 3¹²¹. The previous record was *n* ≤ 3¹².
   - No primary integer plateau exists for *K* ≤ 3·10⁶, which covers *n* < 3^3000001. The 5-adic side alone excludes these, and the 3-adic side alone excludes *L* ≤ 2·10⁶.
   - The largest observed valuations are 10 and 14. A plateau would need valuations of about 0.68*K* and 1.46*L*.
4. **An isometry law (finite-tested; a proof would rest on Phase 17 D3).** The valuation counts match *v*₅(*U*_{1+4*k*} + 4) = 1 + *v*₅(*k* − *k*₀) and *v*₃(*W*_{1+2*z*} + 2) = 1 + *v*₃(*z* − *z*₀) exactly, for single roots *k*₀ ∈ ℤ₅ and *z*₀ ∈ ℤ₃. Assuming this law, zero slack becomes a statement about how well **one explicit 5-adic integer** can be approximated by ordinary integers.

The first unproved inference is the same Diophantine step as before, now isolated as cleanly as possible. The open question is whether *k*₀ mod 5^*e* is at most about 0.37*e* for infinitely many *e*. Equivalently, does *k*₀ have infinitely many zero blocks in base 5 running from about position log₅ *e* to position *e*? A *no* removes the whole error.

## 1. Setting and prior results at the pin

For *x* = α(2,3)α(2,5) with α(2,*c*) = Σ_{*j*≥1} *c*^−*j* 2^−*c*^*j*, let *C*_*n* be the sum of the terms 3^−*i* 5^−*j* 2^−(3^*i*+5^*j*) with *i*, *j* ≥ 1 and 3^*i* + 5^*j* ≤ *n*. Put *R*_*n* = 2^*n* *C*_*n*. In shell (*K*, *L*), *P* = 3^*K* and *Q* = 5^*L* are the largest powers that are at most *n*. The plateau and shape notation (*a*, *d*) are as in [Phase 17 D1](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase17/mixed-product-orbits.md).

- **ST-35 (Phase 17 D3).** D⁺(*x*) ≤ 4/11 if and only if *C*₀ ≤ 4/11, where *C*₀ is the upper density of the *n* with *R*_*n* ∈ ℤ. D3 also shows the following: on any sequence of cutoffs where *C*₀ > 4/11 is realized, the main interval is an **integer plateau of shape (1,1)** whose ratio *Q*/*P* lies in (41/50, 21/25). This step uses the Phase 16 certificate with denominator cap one.
- **GF-276 (Phase 42 §4).** D⁺ ≤ 4/11 + 2.85·10⁻⁴⁵, from a finite grid with *a* ≤ 65, *d* ≤ 95. The remaining slack comes from the discarded strips.
- **Phase 17 D1 and D2.** The torsion tests are *L* ≡ *a* (mod 2) and *K* ≡ *d* (mod 4). The integer case reduces to the depth conditions *v*₃(*L* − α₃) ≥ *K* − 1 and *v*₅(*K* − α₅) ≥ *L* − 1. Fixed lifting depths are attainable, and no integer prefix was found through *n* = 3¹².

I re-derived only what is stated below. I used ST-35 and the D3 main-interval step as given at the pin, with label `Paper proof`. I did not re-check them.

## 2. New exact lemmas

Define the partial-sum numerators

```math
U_K = \sum_{i=1}^{K} 3^{K-i}\, 2^{3^K-3^i}, \qquad W_L = \sum_{j=1}^{L} 5^{L-j}\, 2^{5^L-5^j},
```

so the *K*-th partial sum of α(2,3) is *U*_*K* / (3^*K* 2^*P*). They satisfy *U*_{*K*+1} = 3 · 2^{2·3^*K*} *U*_*K* + 1 and *W*_{*L*+1} = 5 · 2^{4·5^*L*} *W*_*L* + 1.

**Lemma 1 (unit dropping). Paper proof.** For 1 ≤ *i* ≤ *K*, 3^{*K*−*i*} 2^{3^*K*−3^*i*} ≡ 3^{*K*−*i*} (mod 3^{*K*+1}). For 1 ≤ *j* ≤ *L*, 5^{*L*−*j*} 2^{5^*L*−5^*j*} ≡ 5^{*L*−*j*} (mod 5^{*L*+1}). Hence

```math
U_K \equiv \frac{3^K-1}{2} \pmod{3^{K+1}}, \qquad W_L \equiv \frac{5^L-1}{4} \pmod{5^{L+1}} .
```

*Proof.* Write 3^*K* − 3^*i* = 2·3^*i* *m* with *m* = (3^{*K*−*i*} − 1)/2. Since 4 ≡ 1 (mod 3), lifting the exponent gives *v*₃(4^{3^*i* *m*} − 1) = 1 + *i* + *v*₃(*m*) ≥ *i* + 1. In the same way, 5^*L* − 5^*j* = 4·5^*j* *m*′, and *v*₅(16^{5^*j* *m*′} − 1) = 1 + *j* + *v*₅(*m*′) ≥ *j* + 1. Summing the geometric series gives the two congruences. ∎

**Lemma 2 (general plateau numerator). Paper proof.** Let *S* be the set of cells present at a plateau of shell (*K*, *L*). Multiply *R*_*n* by 3^*K* 5^*L* 2^{*P*+*Q*−*n*}, a 2-power unit away from the true numerator. Its 3-part is congruent modulo 3^{*K*+1} to

*E*₃ = Σ_{(*i*,*j*)∈*S*} 3^{*K*−*i*} · 5^{*L*−*j*} 2^{*Q*−5^*j*}.

Its 5-part is congruent modulo 5^{*L*+1} to

*E*₅ = Σ_{(*i*,*j*)∈*S*} 5^{*L*−*j*} · 3^{*K*−*i*} 2^{*P*−3^*i*}.

The reduced denominator is therefore 3^*r* 5^*s*, with *r* = *K* − min(*K*, *v*₃(*E*₃)) and *s* = *L* − min(*L*, *v*₅(*E*₅)). Lemma 1 applied termwise gives this. ∎

**Theorem A (primary plateaus). Paper proof.** On the shape-(1,1) plateau, *S* is the rectangle [1, *K*] × [1, *L*] with the corner removed. Hence

```math
3^K 5^L\, 2^{P+Q-n} R_n = U_K W_L - 1 .
```

By Lemma 1, *U*_*K* ≡ −1/2 (mod 3^*K*) and *W*_*L* + 1/4 has 5-adic valuation exactly *L*. The reduced denominator of a primary plateau is therefore exactly

```math
3^{\,K-\min(K,\ v_3(W_L+2))}\ \cdot\ 5^{\,L-\min(L,\ v_5(U_K+4))} .
```

In particular, the plateau is integral if and only if 3^*K* divides *W*_*L* + 2 and 5^*L* divides *U*_*K* + 4. The ternary condition depends on *K* only through the modulus, and likewise for the quinary condition with *L*. The torsion tests of D1 are the mod-3 and mod-5 shadows of these conditions. Since *W*_*L* + 2 ≡ 0 (mod 3) exactly when *L* is odd, and *U*_*K* + 4 ≡ 2^*K* + 3 (mod 5), they become *L* odd and *K* ≡ 1 (mod 4).

**Corollary B (one-place zero-slack criterion). Paper proof, conditional on the D3 main-interval step and the Phase 16 certificate.** A shell (*K*, *L*) exists only if 5^*L* < 3^{*K*+1} and 3^*K* < 5^{*L*+1}. Since 5^6826 < 3^10000 and 3^14649 < 5^10000, both checked exactly, this forces *L* ≥ ⌊0.6826*K*⌋ and *K* ≥ ⌊1.4649*L*⌋. Assume either

- (i) *v*₅(*U*_*K* + 4) < ⌊0.6826*K*⌋ for all large *K*, or
- (ii) *v*₃(*W*_*L* + 2) < ⌊1.4649*L*⌋ for all large *L*.

Then only finitely many primary integer plateaus exist. By D3, *C*₀ > 4/11 would require infinitely many such plateaus. Hence *C*₀ ≤ 4/11, and ST-35 gives **D⁺(*x*) ≤ 4/11 with zero slack.** ∎

Phase 42 left open a uniform non-coincidence over all pairs of shapes and offsets. Corollary B replaces that requirement by a sufficient condition with one shape and one prime. The condition is stronger than necessary, but it involves an explicit integer sequence with a two-term recurrence.

## 3. Finite certificates

Each run was `python3 -I -B stoneham.py` and `python3 -I -B -O stoneham.py` on Hail (Linux 7.0.0-43-generic x86_64, Python 3.14.4), in `the worker scratch directory`. Both exited with rc = 0, with wall times 52.5 s and 53.5 s. The stdout bytes are identical.

| Item | SHA-256 |
|---|---|
| `stoneham.py` | `10feae0a6398f1a077b082f6bfdd5176390cd90ddcd203990d3d387558f95ac5` |
| stdout (both modes) | `ba4cbd1e7ce9b2c8e394f42a0ad96ea5cbce8a8dca496697d0007f78433b863e` |

All arithmetic uses integers. Exponents are reduced modulo the exact orders 2·3^{*K*−1} and 4·5^{*L*−1} of 2. Every check is an explicit `if … fail()`, so none of them disappears under `-O`.

| Part | What is checked | Result |
|---|---|---|
| A | Brute force of the big-integer numerator of *R*_*n* for every *n* < 3⁹. The exact reduced denominator is compared with the Lemma 2 formula. | All 19,675 nonempty prefixes agree. There are 0 integer prefixes; the only cases with *R*_*n* ∈ ℤ are *n* = 1…7, where the prefix is empty and *R*_*n* = 0. |
| B | Lemma 1, exactly for *K* ≤ 11 and *L* ≤ 7 and modulo 3^{*K*+1} or 5^{*L*+1} for *K*, *L* < 120. The recurrences. The Theorem A equivalence for 77 pairs. The numerator identity *A* = *U*_*K* *W*_*L* − 1 at all 7,035 primary positions *n* < 3⁹. | Pass. |
| C | All 201 shells with *K* ≤ 120 (all *n* < 3¹²¹), with all 10,040 nonempty plateaus of every shape, rectangles included. | **0 integer plateaus.** The smallest reduced denominator is 15, at shell (2,1), shape (1,1). Primary-plateau depths are at most 5 for 3 and at most 3 for 5. |
| D | *v*₅(*U*_*K* + 4) for *K* ≤ 3·10⁶ and *v*₃(*W*_*L* + 2) for *L* ≤ 2·10⁶, computed at precision 5⁶⁴ and 3⁶⁴ with the cubing and fifth-power recurrences, against ⌊0.6826*K*⌋ and ⌊1.4649*L*⌋. | The maxima are **10** (*K* = 642,349) and **14** (*L* = 1,198,395). No primary integer plateau exists for *K* ≤ 3·10⁶; each side alone excludes one. |
| E | Isometry on the torsion sheets. Test *v*₅(*U*_{*K*+4*c*} − *U*_*K*) = 1 + *v*₅(*c*) for 5,570,345 pairs (*K* ≤ 800,001; *c* = *j*·5^*e*, *e* ≤ 7). Test *v*₃(*W*_{*L*+2*c*} − *W*_*L*) = 1 + *v*₃(*c*) for 6,334,303 pairs (*L* ≤ 600,001; *e* ≤ 10). | All pass. |

The Part D histograms show the isometry exactly. For 1 ≤ *m* ≤ 7, the number of *K* ≤ 3·10⁶ with *v*₅ ≥ *m* is 3·10⁶ / (4·5^{*m*−1}): 750,000, 150,000, 30,000, 6,000, 1,200, 240, 48. The ternary counts are likewise 2·10⁶ / (2·3^{*m*−1}). The records determine *k*₀ ≡ 160587 (mod 5⁹) and *z*₀ ≡ 599197 (mod 3¹³), where *K* = 1 + 4*k* and *L* = 1 + 2*z*.

The Part D histograms are finite measurements of an auxiliary integer sequence. They are not digit statistics of *x*.

## 4. What the isometry does and does not give

**Status: Open as a theorem here; finite-tested in Part E.** Phase 17 D3 states that *G*_{*a*,*d*}/*p* is an isometry in the sheet variable. The law below appears to be its integer-index form for shape (1,1), but I did not re-derive the identification of *U*_*K* + 4 with a unit multiple of *G*_{1,1}(*K*).

Assume *v*₅(*U*_{1+4*k*} + 4) = 1 + *v*₅(*k* − *k*₀) for all *k* ≥ 0. Then a primary integer plateau at (*K*, *L*) with *k* = (*K* − 1)/4 needs *v*₅(*k* − *k*₀) ≥ *L* − 1. Since 0 ≤ *k* < 5^{*L*−1}, this means *k* is the least residue of *k*₀ modulo 5^{*L*−1}, with *k* ≈ *K*/4 ≈ 0.37*L*.

So infinitely many primary integer plateaus would make *k*₀ a 5-adic Liouville-type number. Its base-5 digits would have to vanish from position about log₅ *L* to position *L* − 2 for infinitely many *L*. The 3-adic side would also require *z* = (*L* − 1)/2 to be the least residue of *z*₀ modulo 3^{*K*−1}, with 5^*L* close to (5/6)·3^*K*.

The same isometry shows why the usual tools fail:

- **Congruences of fixed depth cannot decide the question.** Every depth *m* is attained in each block of 4·5^{*m*−1} consecutive *K*. The ratio condition is a Beatty condition with irrational slope log 3/log 5, so it does not depend on residues modulo these periods.
- **Strassmann's theorem** limits the number of roots, but it does not control how well integers approximate a root.
- **Ridout's theorem and the Subspace theorem** need an algebraic description of *k*₀ or *z*₀, and none is known. Phase 17 D2 records the same block.

If *k*₀ were a nonnegative rational integer, only one shell could qualify. If *k*₀ is a negative integer or not an integer, its residues grow, and the only escape is the zero blocks described above. Proving that this escape fails needs a quantitative transcendence or irrationality measure for one implicitly defined 5-adic integer. Nothing in the pinned sources provides such a measure.

## 5. Scope, quantifiers and adversarial notes

- The theorem is about **parameters** (*K*, *L*), not digit positions of *x*. The Part D frequencies are densities over *K* and over *L*.
- Corollary B controls only *C*₀ ≤ 4/11 and therefore D⁺ ≤ 4/11. It does not give D⁺ < 4/11, normality or convergence. Normality would need **every** bounded-denominator plateau to have vanishing weight, which means all shapes and all depths. Theorem A's exact denominator covers only the primary shape. Lemma 2 covers the rest but does not separate them.
- Sharpness of the sufficient condition: Corollary B asks for something stronger than necessary. *C*₀ > 4/11 needs infinitely many primary integer plateaus **and** a co-occurring earlier integer plateau, which is the D3 pair problem. A proof of the pair version alone would also suffice.
- Endpoints: the plateaus are half-open intervals [*U*, *V*) between consecutive insertion points. The empty prefix *n* = 5…7 (shell (1,1), *R*_*n* = 0) is the only *R*_*n* ∈ ℤ found in any scan, and it is listed separately.
- Floating point is not used anywhere. The ratio bounds log₅ 3 > 0.6826 and log₃ 5 > 1.4649 are certified by integer power comparisons.

## 6. Claim ledger (F2)

| # | Statement | Evidence label | Prior | New step | Verdict |
|---|---|---|---|---|---|
| F2-1 | Lemma 1 (unit dropping) | Paper proof + Finite certificate (Part B) | Implicit in the D1 "loss formula" | Explicit congruence modulo *p*^{*K*+1} | Accepted (self-checked) |
| F2-2 | Lemma 2 (exact reduced denominator of any plateau) | Paper proof + Finite certificate (A, C) | D1 (denominator divides 3^*K* 5^*L*) | Closed-form *E*₃ and *E*₅ | Accepted (self-checked) |
| F2-3 | Theorem A (primary: 3^*K* ∣ *W*_*L* + 2 and 5^*L* ∣ *U*_*K* + 4; exact denominator) | Paper proof + Finite certificate (B) | D2 root-depth form | Decoupled integer form and exact denominator | Accepted (self-checked) |
| F2-4 | Corollary B (either one-place valuation bound ⇒ D⁺ ≤ 4/11 exactly) | Conditional on D3 and the Phase 16 certificate (Paper proof at the pin) | D3 pair problem | One shape, one prime | Accepted as a conditional implication |
| F2-5 | No integer plateau for *n* < 3¹²¹; no primary integer plateau for *K* ≤ 3·10⁶ | Finite certificate | *n* ≤ 3¹² | Range extension | Accepted |
| F2-6 | Isometry law for *U*_{1+4*k*} + 4 and *W*_{1+2*z*} + 2 | Open (finite-tested on 11.9M differences) | D3 isometry of *G*/*p* | Integer-index form | Deferred: needs identification with D3 or a direct proof |
| F2-7 | Zero slack ⇐ *k*₀ not approximable to 5^{−2.7*k*} by integers *k* | Conditional on F2-6 | — | Reformulation | Open |

Review status: this is self-review by one AI worker. No independent AI or human review has been done, and cross-model review would not count as independent human peer review.

**Benchmark delta for BC-50: zero.** Proposed overlay text, with no permanent edit: "ST-35 zero-slack is implied by a one-place valuation bound *v*₅(*U*_*K* + 4) = *o*(*K*) (Phase 68 F2-4). No integer plateau exists for *n* < 3¹²¹, and no primary integer plateau exists for *K* ≤ 3·10⁶ (finite certificate)."

## 7. Next step most likely to change the decision

1. Prove F2-6 directly. Show that the Mahler coefficients of *k* ↦ (*U*_{1+4*k*} + 4)/5 have a unit linear term, with all higher coefficients divisible by 5. Alternatively, cite and check the D3 isometry with the identification made explicit.
2. Then look for any **lower bound for |*k* − *k*₀|₅ over integers *k*** that beats 5^{−2.7*k*}. This is a much weaker statement than an irrationality measure of exponent 2. A bound of the form *v*₅(*U*_*K* + 4) = *O*(*K*^{1−ε}) would already close BC-50's slack. A promising handle may be the base-variable analyticity noted in D2, since *k*₀ depends analytically on the base β near 2. Combined with the almost-everywhere exclusion there, it may give a Borel–Cantelli statement that a specialization argument could sharpen.
3. This workstream did not touch repository files, git state, the Lambert review, or any shared Hail directory; it used only `the worker scratch directory`. It produced two files, this note and [stoneham.py](stoneham.py).
