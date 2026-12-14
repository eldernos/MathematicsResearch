# T1 · Candidate A at the doubled Padé scale (s = 1, with s = 2 in parallel)

**Status: Open for every benchmark question.** Nothing here proves that ternary 1 recurs in *e* or in 2*e*. Benchmark delta: zero.

**What this note proves (Paper proof, with a Finite certificate for the numerical checks):**

1. The factorial formulas for the Padé rows, the sign (−1)<sup>*k*</sup> of the error and the exact neighbour rule for Candidate A, including *k* = 0, 1 (§1–§2).
2. The one-unit carry lemma and the exact forbidden-suffix languages for both signs (§3–§4).
3. **The numerator gives nothing beyond the denominators.** The width-*L* suffix of *A*<sub>*k*</sub> is −ρ<sub>*k*</sub>*Q*<sub>*k*</sub><sup>−1</sup> mod 3<sup>*L*</sup>, and ρ<sub>*k*</sub> ≡ 2(−1)<sup>*k*+1</sup>*s*3<sup>*m*</sup>*Q*<sub>*k*−1</sub><sup>−1</sup> (mod *Q*<sub>*k*</sub>). So the row-*k* test depends only on (*Q*<sub>*k*−1</sub>, *Q*<sub>*k*</sub>, *k*) (§5).
4. **Lossless-reduction theorem.** On any infinite set of rows, the Candidate A test is *equivalent* to avoiding 1 from the fixed cut *N*. The "unbounded trit-1 count of the rational prefixes" is equivalent to infinitely many 1s. Candidate A is therefore an exact reformulation. It is not an arithmetic constraint (§6).
5. **Factorial-sum check.** At the doubled scale no factorial term vanishes modulo 3<sup>*m*</sup>, and modulo *Q*<sub>*k*</sub> the sums have no visible cancellation. Congruences modulo any *M* coprime to *Q*<sub>*k*</sub> carry no information about the floor (§7).
6. **Scale ceiling and a quantitative boundary.** Row *k* carries information about *e* only up to 3<sup>*m*</sup> ≍ *Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>, which is about *Q*<sub>*k*</sub><sup>2+o(1)</sup>. A row-by-row counting contradiction would need a scale of about *Q*<sub>*k*</sub><sup>λ</sup> with λ > 1/(1 − log<sub>3</sub>2) ≈ 2.7095. The ceiling is proved. The size of the admissible set is a heuristic (§8).

Verdict on Candidate A: **repaired and accepted as an exact reformulation, refuted as a source of new arithmetic.** The first unproved implication is unchanged from the target. One would have to show that the residue in §5 leaves the language Λ for some arbitrarily late row, and that statement *is* fixed-cut non-avoidance (§6).

The first-round items the brief requires (§3) are at the end in §10.

---

## 1. Rows, factorial formulas and the signed error

Put *Q*<sub>0</sub> = *Q*<sub>1</sub> = *E*<sub>0</sub> = 1, *E*<sub>1</sub> = 3 and *V*<sub>*k*+1</sub> = (4*k*+2)*V*<sub>*k*</sub> + *V*<sub>*k*−1</sub> for *k* ≥ 1. Let

```math
P_k(x)=\sum_{j=0}^{k} a_k(j)\,x^j,\qquad a_k(j)=\frac{(2k-j)!}{j!\,(k-j)!}.
```

**Lemma 1.1 (Paper proof).** *P*<sub>*k*+1</sub>(*x*) = (4*k*+2)*P*<sub>*k*</sub>(*x*) + *x*²*P*<sub>*k*−1</sub>(*x*) for *k* ≥ 1, *P*<sub>0</sub> = 1 and *P*<sub>1</sub> = 2 + *x*. Hence *E*<sub>*k*</sub> = *P*<sub>*k*</sub>(1) and *Q*<sub>*k*</sub> = *P*<sub>*k*</sub>(−1). These are the brief's factorial sums, with signs retained.

*Proof.* Compare the coefficients of *x*<sup>*j*</sup>, 0 ≤ *j* ≤ *k*. Multiply the claimed identity *a*<sub>*k*+1</sub>(*j*) = (4*k*+2)*a*<sub>*k*</sub>(*j*) + *a*<sub>*k*−1</sub>(*j*−2) by *j*!(*k*+1−*j*)!/(2*k*−*j*)!. The left side becomes (2*k*+2−*j*)(2*k*+1−*j*) = (4*k*+2)(*k*+1) − (4*k*+3)*j* + *j*². The right side becomes (4*k*+2)(*k*+1−*j*) + *j*(*j*−1), which is the same polynomial. The convention *a*<sub>*k*−1</sub>(−1) = *a*<sub>*k*−1</sub>(−2) = 0 covers *j* < 2. The top coefficient *j* = *k*+1 reads 1 = 0 + 1. Since *x*² = 1 at *x* = ±1, the evaluations satisfy the integer recurrence. The initial values are *P*<sub>1</sub>(1) = 3 and *P*<sub>1</sub>(−1) = 1. ∎

These are the reverse Bessel polynomials, 2<sup>*k*</sup>θ<sub>*k*</sub>(*x*/2), with their standard three-term recurrence. Lemma 1.1 is self-contained, so no external input is used. The exact check covers 0 ≤ *k* ≤ 92.

**Lemma 1.2 (Paper proof from the kernel-verified determinant and strict error).** Write *e* − *E*<sub>*k*</sub>/*Q*<sub>*k*</sub> = (−1)<sup>*k*</sup>τ<sub>*k*</sub>. Then

```math
\frac{2}{Q_kQ_{k+1}}\Bigl(1-\frac{Q_k}{Q_{k+2}}\Bigr)<\tau_k<\frac{2}{Q_kQ_{k+1}} .
```

*Proof.* The determinant *E*<sub>*k*+1</sub>*Q*<sub>*k*</sub> − *E*<sub>*k*</sub>*Q*<sub>*k*+1</sub> = 2(−1)<sup>*k*</sup> gives *E*<sub>*k*+1</sub>/*Q*<sub>*k*+1</sub> − *E*<sub>*k*</sub>/*Q*<sub>*k*</sub> = 2(−1)<sup>*k*</sup>/(*Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>). The strict error |*Q*<sub>*k*</sub>*e* − *E*<sub>*k*</sub>| < 2/*Q*<sub>*k*+1</sub> gives convergence to *e*. Hence *e* − *E*<sub>*k*</sub>/*Q*<sub>*k*</sub> = Σ<sub>*j*≥*k*</sub> 2(−1)<sup>*j*</sup>/(*Q*<sub>*j*</sub>*Q*<sub>*j*+1</sub>). This alternating series has strictly decreasing terms, because *Q* is strictly increasing from *k* = 1 and *Q*<sub>0</sub>*Q*<sub>1</sub> = 1 < 7 = *Q*<sub>1</sub>*Q*<sub>2</sub>. ∎

From the determinant, gcd(*E*<sub>*k*</sub>, *Q*<sub>*k*</sub>) divides 2. Both rows are odd, so the gcd is 1. Also 3 ∤ *Q*<sub>*k*</sub>, because the residues of *Q*<sub>*k*</sub> mod 3 repeat 1, 1, 1, 2, 2, 2.

## 2. Candidate A: the exact neighbour rule

Fix *s* ∈ {1, 2}. Let *m* = *m*<sub>*k*</sub> be the largest *m* ≥ 0 with 2*s*3<sup>*m*</sup> ≤ *Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>. It exists for every *k* ≥ 1, since *Q*<sub>1</sub>*Q*<sub>2</sub> = 7. It fails only at *k* = 0. Put *Y* = 3<sup>*m*</sup>*sE*<sub>*k*</sub>/*Q*<sub>*k*</sub>, *X* = 3<sup>*m*</sup>*se*, *A*<sub>*k*</sub> = ⌊*Y*⌋ and *B*<sub>*k*</sub> = ⌊*X*⌋. Let θ = 3<sup>*m*</sup>*s*τ<sub>*k*</sub> < 2*s*3<sup>*m*</sup>/(*Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>) ≤ 1.

**Proposition 2.1 (Paper proof).** *X* = *Y* + (−1)<sup>*k*</sup>θ with 0 < θ < 1. Therefore:

- for *k* even, *B*<sub>*k*</sub> ∈ {*A*<sub>*k*</sub>, *A*<sub>*k*</sub>+1}, and *B*<sub>*k*</sub> = *A*<sub>*k*</sub>+1 exactly when {*Y*} > 1 − θ;
- for *k* odd, *B*<sub>*k*</sub> ∈ {*A*<sub>*k*</sub>−1, *A*<sub>*k*</sub>}, and *B*<sub>*k*</sub> = *A*<sub>*k*</sub>−1 exactly when {*Y*} < θ.

For *k* ≥ 2, *Y* is not an integer, since *Q*<sub>*k*</sub> > 1 is coprime to 3*sE*<sub>*k*</sub>. For *k* = 1, *Y* is an integer and *B*<sub>1</sub> = *A*<sub>1</sub> − 1 holds automatically. For example, with *s* = 1 and *m*<sub>1</sub> = 1: 3*e* = 8.15… gives *B*<sub>1</sub> = 8 and *A*<sub>1</sub> = 9.

At the maximal *m*, the ratio 2*s*3<sup>*m*</sup>/(*Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>) lies in (1/3, 1], so θ is typically a constant fraction of 1. **Corrections are common, not rare.** They occur on 48 of 90 rows for *s* = 1 and on 57 of 90 for *s* = 2. Testing only the last trit of *A*<sub>*k*</sub> gives false positives on 12 and 18 rows respectively. These figures are finite measurements from [the exact check](hail.txt).

At a common scale *m* ≤ *m*<sub>*k*</sub> (*k* even), the real difference between consecutive rows is 2*s*3<sup>*m*</sup>/(*Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>) ≤ 1, so *A*<sub>*k*+1</sub> − *A*<sub>*k*</sub> ∈ {0, 1}. Then *B* = *A*<sub>*k*</sub> whenever *A*<sub>*k*+1</sub> = *A*<sub>*k*</sub>. If *A*<sub>*k*+1</sub> = *A*<sub>*k*</sub> + 1, the two rows bracket *B* and do not decide it. Adjacent coupling thus resolves at most the final carry. This is the integer form of the Phase 66 two-column coupling (*T1.md* §3.2).

**Prior art in the project.** The doubled range 12·3<sup>*i*</sup> ≤ *Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub> already appears in Phase 66 *T1.md* Theorem 3.2, which gives a sliding forcing arc and exact non-wrapping under avoidance. Candidate A packages that whole prefix as one floor. It is not a new scale.

## 3. The one-unit carry lemma

For an integer *n* and *L* ≥ 0, let *S*<sub>*L*</sub>(*n*) be the word of the last *L* trits of *n* mod 3<sup>*L*</sup>, with leading zeros. Let *c*(*w*) be the number of 1s in *w*.

**Lemma 3.1 (Paper proof).** Let *w* = *S*<sub>*L*</sub>(*n*). Then *c*(*S*<sub>*L*</sub>(*n*+1)) − *c*(*w*) equals:

- +1 if the rightmost trit of *w* that is not 2 is a 0;
- −1 if that trit is a 1;
- 0 if there is no such trit, that is, *w* = 2<sup>*L*</sup>, which includes the empty suffix *L* = 0.

The borrow *n* → *n* − 1 is the inverse map. Its change is +1, −1 or 0 according as the rightmost trit that is not 0 is a 2, is a 1, or does not exist (*w* = 0<sup>*L*</sup>).

*Proof.* Write *w* = *u d* 2<sup>*t*</sup> with *d* ∈ {0, 1}. Then *w* + 1 = *u* (*d*+1) 0<sup>*t*</sup>, and only *d* changes its membership in {1}. When *w* = 2<sup>*L*</sup>, the carry leaves the window: 2<sup>*L*</sup> + 1 ≡ 0<sup>*L*</sup>, which is the wraparound case. Trits above position *L*, including a carry across the radix point, are invisible modulo 3<sup>*L*</sup>. ∎

**Positions.** *se* is irrational, so ⌊3<sup>*m*</sup>*se*⌋ = 3<sup>*m*</sup>⌊*se*⌋ + Σ<sub>*i*≤*m*</sub> *d*<sub>*i*</sub>3<sup>*m*−*i*</sup> with no terminating ambiguity. For 0 ≤ *N* < *m*, the word *S*<sub>*m*−*N*</sub>(*B*<sub>*k*</sub>) is *d*<sub>*N*+1</sub> ⋯ *d*<sub>*m*</sub>. Exhaustive check: widths 0 to 7.

## 4. Forbidden-suffix languages

Fix *N* and *L* = *m*<sub>*k*</sub> − *N* ≥ 1. Define

- Λ<sub>+</sub> = {0,2}<sup>*L*</sup> ∪ {*u* 1 2<sup>*t*</sup> : *u* ∈ {0,2}<sup>*L*−1−*t*</sup>, 0 ≤ *t* ≤ *L*−1} for even *k*;
- Λ<sub>−</sub> = {0,2}<sup>*L*</sup> ∪ {*u* 1 0<sup>*t*</sup> : *u* ∈ {0,2}<sup>*L*−1−*t*</sup>, 0 ≤ *t* ≤ *L*−1} for odd *k*.

**Proposition 4.1 (Paper proof).** If *d*<sub>*i*</sub>(*se*) ≠ 1 for *N* < *i* ≤ *m*<sub>*k*</sub>, then *S*<sub>*L*</sub>(*A*<sub>*k*</sub>) ∈ Λ<sub>(−1)<sup>*k*</sup></sub>.

**Located survivors.** Let *w* = *S*<sub>*L*</sub>(*A*<sub>*k*</sub>), and call its rightmost trit that is not 2 (for even *k*) or not 0 (for odd *k*) the *pivot*. Every 1 of *w* other than the pivot is a genuine digit 1 of *se* at the same position. In particular, *c*(*w*) ≥ 2 forces a 1 in *d*<sub>*N*+1</sub> ⋯ *d*<sub>*m*</sub> at a known position. Only the pivot and the trailing run after it carry uncertainty, and that uncertainty does not spread to other positions.

*Proof.* By Proposition 2.1 and Lemma 3.1, *S*(*B*) is *w*, or *w*+1 (*k* even), or *w*−1 (*k* odd). In each case only the pivot and its trailing run change. Set *v* = *S*(*B*) ∈ {0,2}<sup>*L*</sup>.

- If *B* = *A*, then *w* = *v*.
- If *k* is even and *B* = *A*+1, then either *v* = *u* 2 0<sup>*t*</sup> and *w* = *u* 1 2<sup>*t*</sup>, or *v* = 0<sup>*L*</sup> and *w* = 2<sup>*L*</sup>.
- If *k* is odd and *B* = *A*−1, then either *v* = *u* 0 2<sup>*t*</sup> and *w* = *u* 1 0<sup>*t*</sup>, or *v* = 2<sup>*L*</sup> and *w* = 0<sup>*L*</sup>. ∎

## 5. The arithmetic form, and why the numerator adds nothing

Let ρ<sub>*k*</sub> = 3<sup>*m*</sup>*sE*<sub>*k*</sub> mod *Q*<sub>*k*</sub>. Then *A*<sub>*k*</sub>*Q*<sub>*k*</sub> = 3<sup>*m*</sup>*sE*<sub>*k*</sub> − ρ<sub>*k*</sub>, and 3<sup>*m*</sup> ≡ 0 (mod 3<sup>*L*</sup>) since *L* ≤ *m*. Using 3 ∤ *Q*<sub>*k*</sub>:

```math
A_k \equiv -\rho_k\,Q_k^{-1} \pmod{3^{L}} .
```

Reduce the determinant modulo *Q*<sub>*k*</sub> and use *Q*<sub>*k*+1</sub> ≡ *Q*<sub>*k*−1</sub> (mod *Q*<sub>*k*</sub>):

```math
\rho_k \equiv 2(-1)^{k+1}\,s\,3^{m}\,Q_{k-1}^{-1} \pmod{Q_k}.
```

**Corollary 5.1 (Paper proof; exact check for 1 ≤ *k* ≤ 90 and both *s*).** The scale *m*<sub>*k*</sub> is a function of *Q*<sub>*k*</sub>((4*k*+2)*Q*<sub>*k*</sub> + *Q*<sub>*k*−1</sub>). So the whole Candidate A test at row *k* is a function of the consecutive denominator pair (*Q*<sub>*k*−1</sub>, *Q*<sub>*k*</sub>) and the parity of *k*. Under fixed-cut avoidance it reads

```math
\bigl(-\rho_k\,Q_k^{-1} \bmod 3^{L}\bigr)\in \Lambda_{(-1)^k},\qquad L=m_k-N .
```

The "true numerator" is therefore exactly the Phase 66 T2 inverse-of-the-preceding-denominator datum. The surrogate in *Ternary.md* varies precisely *r* = *Q*′<sub>*k*−1</sub>, and Candidate A sees nothing else. Any obstruction preserving (*Q*<sub>*k*−1</sub>, *Q*<sub>*k*</sub>) up to the scale constraint also preserves the Candidate A test. A Candidate A proof must therefore use a property of the actual *sequence* of denominator pairs, which is exactly the T2 question (Candidate B, item 4).

## 6. The lossless-reduction theorem

**Theorem 6.1 (Paper proof).** Fix *s* ∈ {1, 2}, *N* ≥ 0 and any infinite set *K* of rows *k* ≥ 1. The following are equivalent.

(a) *d*<sub>*i*</sub>(*se*) ≠ 1 for every *i* > *N*.

(b) *S*<sub>*m*<sub>*k*</sub>−*N*</sub>(*A*<sub>*k*</sub>) ∈ Λ<sub>(−1)<sup>*k*</sup></sub> for every *k* ∈ *K* with *m*<sub>*k*</sub> > *N*.

Moreover, with *N* = 0, sup<sub>*k*∈*K*</sub> *c*(*S*<sub>*m*<sub>*k*</sub></sub>(*A*<sub>*k*</sub>)) = ∞ holds if and only if *se* has infinitely many ternary 1s.

*Proof.* (a) ⇒ (b) is Proposition 4.1.

(b) ⇒ (a). Suppose *d*<sub>*i*</sub> = 1 for some *i* > *N*. The number *se* is irrational, so there are positions *j*<sub>2</sub>, *j*<sub>0</sub> > *i* with *d*<sub>*j*<sub>2</sub></sub> ≠ 2 and *d*<sub>*j*<sub>0</sub></sub> ≠ 0. Choose *k* ∈ *K* with *m*<sub>*k*</sub> > max(*j*<sub>0</sub>, *j*<sub>2</sub>), which is possible because *m*<sub>*k*</sub> → ∞. Let *v* = *S*(*B*<sub>*k*</sub>) and *w* = *S*(*A*<sub>*k*</sub>).

- If *B* = *A*, the 1 at *i* lies in *w*. Membership in Λ<sub>+</sub> would make every later trit 2, contradicting *j*<sub>2</sub>. Membership in Λ<sub>−</sub> would make every later trit 0, contradicting *j*<sub>0</sub>.
- If *k* is even and *B* = *A*+1, write *v* = *x δ* 0<sup>*t*</sup> with δ ≠ 0 at position *p*. Then *w* = *x* (δ−1) 2<sup>*t*</sup>. If *p* > *i*, then *w* keeps the 1 at *i*, and its pivot is δ − 1. If δ − 1 = 1, *w* has two 1s. If δ − 1 = 0, the pivot is not 1. Either way *w* ∉ Λ<sub>+</sub>. If *p* = *i*, then *d*<sub>*i*+1</sub> = ⋯ = *d*<sub>*m*</sub> = 0, contradicting *j*<sub>0</sub>. The case *p* < *i* is impossible.
- If *k* is odd and *B* = *A*−1, the argument is symmetric, with *v* = *x δ* 2<sup>*t*</sup>, δ ≠ 2, and the contradiction coming from *j*<sub>2</sub>.

For the count statement, Lemma 3.1 gives |*c*(*S*(*A*<sub>*k*</sub>)) − *c*(*S*(*B*<sub>*k*</sub>))| ≤ 1. Here *c*(*S*<sub>*m*<sub>*k*</sub></sub>(*B*<sub>*k*</sub>)) = #{*i* ≤ *m*<sub>*k*</sub> : *d*<sub>*i*</sub> = 1}, and *m*<sub>*k*</sub> → ∞. ∎

**Consequence for brief items 3 and 4.** Imposing the test along the one initialized trajectory, for every row, is *equivalent* to the avoidance hypothesis, on every infinite subsequence of rows. The coupled succession of scales adds no constraint, because the successive suffixes are nested prefixes of one point of the middle-thirds Cantor set. It cannot yield a contradiction without a new input about which points of that set the specific Padé sequence can approximate. Item 4's "unbounded count" route is exactly a reduction, as the brief anticipated.

**The global fixed-cut form.** Avoidance from *N* holds exactly when *x* = {3<sup>*N*</sup>*se*} lies in the Cantor set *C*. By Lemma 1.2 it then implies dist({3<sup>*N*</sup>*sE*<sub>*k*</sub>/*Q*<sub>*k*</sub>}, *C*) < 2*s*3<sup>*N*</sup>/(*Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>) for all *k*. A contradiction would need a theorem that no point of *C* has this particular Hurwitz-type sequence of best-approximation denominators (the continued fraction of *e* is [2; 1, 2, 1, 1, 4, 1, 1, 6, …]). We know of no such theorem, and none is claimed. Its status is **Open**.

## 7. Factorial sums at the needed moduli (brief item 5)

- **Modulo 3<sup>*L*</sup>.** The term *a*<sub>*k*</sub>(*j*) = C(2*k*−*j*, *k*)·*k*!/*j*!. Its 3-adic valuation is at most *v*<sub>3</sub>(*k*!) + log<sub>3</sub>(2*k*) < *k*/2 + log<sub>3</sub>(2*k*). But *m*<sub>*k*</sub> ≥ 2 log<sub>3</sub> *Q*<sub>*k*</sub> − *O*(1), and *Q*<sub>*k*</sub> ≥ *k*!, so *m*<sub>*k*</sub> ≫ *k* log *k*. For large *k*, *no term vanishes modulo 3<sup>m</sup>*, and even at *L* = *m* − *N* there is no truncation. Measured maximal valuations against *m*: 6 vs 51 at *k* = 10, 10 vs 126 at *k* = 20, 19 vs 300 at *k* = 40, and 40 vs 698 at *k* = 80.
- **Modulo *Q*<sub>*k*</sub>.** The floor depends on *E*<sub>*k*</sub> only through ρ<sub>*k*</sub>, a residue modulo *Q*<sub>*k*</sub> (§5). The sums ±*a*<sub>*k*</sub>(*j*) have no reduction modulo the large modulus *Q*<sub>*k*</sub>, which is coprime to 6. The only identity available there is the determinant, already used in §5.
- **Small congruences.** If a prime divides $k!/j!$, the corresponding term vanishes modulo that prime. Prescribing $E_k$ modulo an integer coprime to $Q_k$ by itself leaves its residue modulo $Q_k$ free by CRT. That is a statement about relaxed integer data only. The initialized recurrence fixes both residues.

**Simultaneous use with signs.** *E*<sub>*k*</sub> + *Q*<sub>*k*</sub> = 2 Σ<sub>*j* even</sub> *a*<sub>*k*</sub>(*j*) and *E*<sub>*k*</sub> − *Q*<sub>*k*</sub> = 2 Σ<sub>*j* odd</sub> *a*<sub>*k*</sub>(*j*). Combined with gcd(*E*<sub>*k*</sub>, *Q*<sub>*k*</sub>) = 1, this changes nothing modulo *Q*<sub>*k*</sub>, because ρ<sub>*k*</sub> already encodes *E*<sub>*k*</sub> mod *Q*<sub>*k*</sub> exactly. No cancellation was found that acts at the required growing modulus.

## 8. Scale ceiling and the counting boundary

**Proposition 8.1 (Paper proof, scale ceiling).** If 3<sup>*m*′</sup>*s*τ<sub>*k*</sub> ≥ 1, then ⌊3<sup>*m*′</sup>*sE*<sub>*k*</sub>/*Q*<sub>*k*</sub>⌋ ≠ ⌊3<sup>*m*′</sup>*se*⌋. By Lemma 1.2 this happens as soon as 3<sup>*m*′</sup> ≥ *Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>/(2*s*(1 − *Q*<sub>*k*</sub>/*Q*<sub>*k*+2</sub>)). This bounds the scale of equality of floors from above. It gives no matching lower bound for the last equal floor because of possible boundary crossings. The floors differ. Once their distance exceeds one, the one-unit carry lemma no longer applies directly. Since log *Q*<sub>*k*+1</sub>/log *Q*<sub>*k*</sub> → 1, the ceiling is about *Q*<sub>*k*</sub><sup>2+o(1)</sup>.

**Heuristic boundary (not a proof).** Among the residues 0 ≤ ρ < *Q*<sub>*k*</sub>, those with ρ/*Q*<sub>*k*</sub> within the depth-*L* Cantor cylinders number about *Q*<sub>*k*</sub>(2/3)<sup>*L*</sup> + *O*(2<sup>*L*</sup>*Q*<sub>*k*</sub>3<sup>−*L*</sup>). With 3<sup>*L*</sup> ≈ *Q*<sub>*k*</sub><sup>2</sup> this is about *Q*<sub>*k*</sub><sup>2 log<sub>3</sub> 2 − 1</sup>, roughly *Q*<sub>*k*</sub><sup>0.262</sup>, so many admissible residues are expected in each row. A row-by-row counting contradiction would need 3<sup>*L*</sup> ≥ *Q*<sub>*k*</sub><sup>λ</sup> with λ > 1/(1 − log<sub>3</sub>2) ≈ 2.7095, beyond the proved ceiling of 2 + o(1). Even then, counting gives only a heuristic for one specified residue. Proving that admissible residues with an actual preceding denominator really exist at the doubled scale would need an equidistribution input beyond *Ternary.md* (whose range is *M*3<sup>*L*</sup> ≤ *q*<sup>1/2−ε</sup>). That input is **not** established here.

## 9. Fallback and the next executable step

- **Different missing premise.** Abandon single-row tests. Seek a property of the sequence (*Q*<sub>*k*−1</sub>, *Q*<sub>*k*</sub>)<sub>*k*</sub>, such as growth of the partial quotients 4*k*+2 or the resulting continued-fraction pattern of *e*, that is incompatible with dist({3<sup>*N*</sup>*s* · *E*<sub>*k*</sub>/*Q*<sub>*k*</sub>}, *C*) ≪ 3<sup>*N*</sup>/(*Q*<sub>*k*</sub>*Q*<sub>*k*+1</sub>) for all *k*. Concretely, ask whether a point of *C* can have convergent denominators *Q*<sub>*k*</sub> with *Q*<sub>*k*+1</sub>/*Q*<sub>*k*</sub> ~ 4*k*. Note that the ×3 map on *C* rescales the approximation constants by 3<sup>*N*</sup>. If a construction of a Cantor point with partial quotients 1, 1, 2*n* patterns exists, it is the decisive counterexample family for every approach that uses only the continued-fraction shape. Neither direction is settled here.
- **For *s* = 2.** All statements above hold verbatim with *s* = 2. They provide no simultaneous control of both multipliers.

## 10. First-round items (brief §3)

| Item | Content |
|---|---|
| Requested conclusion | ∀*N* ∃*i* > *N*: *d*<sub>*i*</sub>(*se*) = 1, for *s* = 1 (fixed), or for *s* = 2 (fixed) |
| Closest earlier theorem | Phase 66 *T1.md* Thm 3.2 (doubled-range forcing arc); GF-480 (alternation criterion) |
| First unproved implication | ∃ arbitrarily late *k*: −ρ<sub>*k*</sub>*Q*<sub>*k*</sub><sup>−1</sup> mod 3<sup>*L*</sup> ∉ Λ<sub>±</sub>. By Thm 6.1 this is equivalent to the target |
| Quick refutation test | Does the numerator add data beyond (*Q*<sub>*k*−1</sub>, *Q*<sub>*k*</sub>)? Executed: no (§5, exact for *k* ≤ 90) |
| Fallback | §9: a continued-fraction or Cantor-set approximation theorem for the actual denominator sequence |

## Verification (Finite certificate)

[`candidate_a_check.py`](candidate_a_check.py) uses exact integers and rationals, with an enclosure of *e* from 900 factorial-series terms. It checks the factorial formulas, the determinant, the error sign and the strict error for *k* ≤ 90. It runs the carry lemma exhaustively for widths up to 7. For both *s* and 1 ≤ *k* ≤ 90 it checks the neighbour rule, the suffix-residue identity and the denominator-only formula for ρ<sub>*k*</sub>. It also checks the valuation table. It reports zero failures.

The [standalone log](../V/standalone.log) records both normal and optimized Hail checks. The verification of the carry languages is also in [A](../A/proof.md). The exact infinite continued fraction fixes its value. Any proposal to vary it must explicitly say which initialization or quotients change.
