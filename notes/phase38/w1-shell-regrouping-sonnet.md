# Phase 38 · Wave I · Track D — Shell regrouping and recursive partition rules (independent Sonnet approach)

Author: `W1-D-Sonnet` (Claude Sonnet 5.5, high effort). Base commit `780f4fb`. Companion script: [`scripts/phase38_shell_regrouping_sonnet.py`](../../scripts/phase38_shell_regrouping_sonnet.py).

**Cross-model review is not independent human peer review.** Nothing here has been seen by a human referee. No benchmark status, registry entry, README paragraph, atlas page or site page is changed by this note. No normality or discrepancy statement about any classical constant follows from it.

## 0. Summary

Take the binary Taylor series of ln 2, *a*<sub>*m*</sub> = 1/(*m* 2<sup>*m*</sup>). A *regrouping* rewrites the series as a sum of finite blocks, each with a dyadic sum. The question for Track D is how late a term must wait before its block is finished, and what stays unfinished at a cutoff *N*. I answer it exactly for signed regroupings and compare with the positive partitions of SY-10 and OP-19.

Main results, each with its scope:

1. **Open-state calculus (Theorem A1, Paper proof).** Signed regroupings of any series are the same thing as sequences of integer "open vectors" *U*<sub>*N*</sub> with *U*<sub>*N*</sub> ≡ *P*<sub>*N*</sub> modulo dyadic rationals. Positive partitions are the 0/1-valued ones that never reopen an index.
2. **Exact class-level window (Theorem G, Paper proof).** For any series of rationals, the latest index that may be the lowest open index at cutoff *N* is an explicit minimum over primes. For ln 2 it equals min<sub>*p*</sub> *q*⌊*N*/*q*⌋ with *q* = *p*<sup>*e*</sup>. It always lies in (*N*/2, *p*\*], where *p*\* is the least prime above *N*/2. So the signed delay ratio is exactly 2 and no observation schedule improves it (Corollary G2).
3. **Explicit two-term transducer (Theorem B2, Paper proof).** One finite-state rule per odd *d* produces blocks *u*<sub>*J*−1</sub>*a*<sub>*d*2<sup>*J*−1</sup></sub> + (1 − *u*<sub>*J*</sub>)*a*<sub>*d*2<sup>*J*</sup></sub> with dyadic sums, total weight 1 per index, completion index exactly 2*m*, and heights below *d*/2 + 1. The rule is eventually periodic in the level *J*.
4. **Diameter theorem (Theorem D1, Paper proof).** Every signed regrouping has, for each odd prime *p*, a block meeting both *p* and a multiple of *p* that is at least 2*p*. Hence block diameter ratio ≥ 2, attained by Theorem B2. Positive blocks have unbounded ratio by SY-10. No regrouping, signed or positive, is confined to shells [*r*<sup>*k*</sup>, *r*<sup>*k*+1</sup>) for any *r* > 1.
5. **Sparse open states (Theorem B6, Paper proof).** The unfinished set can be reduced to about π(*N*) indices. Any signed regrouping needs (1 − *o*(1))π(*N*). The registered positive bound (SY-10) is a constant times *N* log log *N*/log *N*, a factor log log *N* larger.
6. **Universal relations and heights (Section 4).** The vectors (1, −4) and (1, −3, −3) on the indices (*p*, 2*p*) and (*p*, 2*p*, 3*p*) have dyadic sums for every odd prime *p*. These are explicit height-3 and height-4 local certificates, against positive local delay *p*·*k*(*p*) with *k*(*p*) up to 11 in range.
7. **Factorial series (Section 5).** SY-15 for *e* is preserved. A signed block with maximal index *M* needs a coefficient of absolute value at least odd(*M*) at *M* (Theorem F1, Paper proof). Signed evasion exists and is circular: it is a dyadic truncation of *e*. For 1/*e* the only positive dyadic subset of {3,…,15} is {3,4}.
8. **BBP, Vacca/γ, Lambert, selective retention (Sections 6–9).** Class-level windows for BBP (ratio ≈ 4), the Vacca shell identity with a weight-gap anomaly at 7², the 2-adic level decomposition of Lambert series with a carry-free digit theorem, and prime-retention windows.
9. **Mitigation (Section 10).** Alternative observation clocks cannot reduce the signed delay below 2. The unfinished aggregate keeps exactly the odd denominator of the Taylor prefix at every cutoff, so no regrouping erases that information.

## 1. Evidence labels

| Label | Meaning in this note |
|---|---|
| Kernel-verified | Not used. No Lean statement is added. |
| Lean-supported paper proof | Not used. |
| Paper proof | Proof written here (or in the cited earlier note), not machine checked. |
| Finite certificate | Exact rational or integer computation over a stated finite range or box. The script tags these `[exact]` (identity on a range) or `[finite]` (exhaustive search); both are finite certificates. |
| Conditional | Not used as a conclusion. |
| External input | A published theorem or an earlier-phase statement, cited and not re-proved. |
| Open | Not resolved here. |

The script has no floating point. Its only division is of `Fraction` values. It exits 0 in about 4 seconds, printing `checks passed: exact=34624, finite=1934`. Finite digit statistics are never used. Tables marked `[table]` in the script are measurements only.

## 2. Framework

Let *R* = ℤ[1/2] and let *g*<sub>*m*</sub> be the class of *a*<sub>*m*</sub> in ℚ/*R*. Write *m* = 2<sup>*s*</sup>*o* with *o* odd. Then *g*<sub>*m*</sub> has order *o*, because *a*<sub>*m*</sub> = 2<sup>−(*m*+*s*)</sup>/*o* and the numerator is a unit modulo *o*. Put *P*<sub>*N*</sub> = ∑<sub>*m*≤*N*</sub> *a*<sub>*m*</sub> and let *e*<sub>*p*</sub>(*N*) = *v*<sub>*p*</sub>(den *P*<sub>*N*</sub>) for odd primes *p*.

Write *e*<sub>*m*</sub> (also *e*(*m*)) for the *m*-th unit vector. A **signed regrouping** is a locally finite family of blocks *c*<sup>(*G*)</sup> ∈ ℤ<sup>(ℕ)</sup> with ∑<sub>*m*</sub> *c*<sup>(*G*)</sup><sub>*m*</sub>*a*<sub>*m*</sub> ∈ *R* for every block and ∑<sub>*G*</sub> *c*<sup>(*G*)</sup><sub>*m*</sub> = 1 for every index *m*. A **positive partition** is the case where each block is a set of indices with all coefficients +1 and the blocks are disjoint. An **exact signed regrouping** states its multiplicity identity explicitly; nothing is assumed about original terms being used once.

Release times: block *G* is *released at N* if its largest index is *N*. The **open vector** is *U*<sub>*N*</sub> = ∑<sub>*n*≤*N*</sub> *e*<sub>*n*</sub> − ∑ of all blocks released by *N*. The completed sum is *C*<sub>*N*</sub>, the sum of values of released blocks.

**Theorem A1 (open-state equivalence; Paper proof; repaired per `R4-Sol` D1).** Let *U*<sub>*N*</sub> ∈ ℤ<sup>*N*</sup> (*N* ≥ 0, *U*<sub>0</sub> = 0) and define the step-*N* release *R*<sub>*N*</sub> = *U*<sub>*N*−1</sub> + *e*<sub>*N*</sub> − *U*<sub>*N*</sub> (assigned release label *N* ≥ max supp *R*<sub>*N*</sub>; for canonical actual-release blocks, impose the normalization that every nonzero *R*<sub>*N*</sub> has max supp *R*<sub>*N*</sub> = *N*).

1. If ⟨*U*<sub>*N*</sub>, *a*⟩ ≡ *P*<sub>*N*</sub> modulo *R* for every *N*, then every ⟨*R*<sub>*N*</sub>, *a*⟩ ∈ *R*.
2. Telescoping gives ∑<sub>*n*≤*T*</sub> *R*<sub>*n*</sub>(*m*) = [*m* ≤ *T*] − *U*<sub>*T*</sub>(*m*). Hence the release sequence is locally finite with total index weight 1 at every *m* iff every coordinate *U*<sub>*N*</sub>(*m*) is eventually 0.
3. *C*<sub>*N*</sub> = *P*<sub>*N*</sub> − ⟨*U*<sub>*N*</sub>, *a*⟩. Thus *C*<sub>*N*</sub> converges to ∑<sub>*m*≥1</sub> *a*<sub>*m*</sub> **iff** ⟨*U*<sub>*N*</sub>, *a*⟩ → 0 (coordinatewise vanishing alone is insufficient: e.g. *a*<sub>*m*</sub> = 2<sup>−*m*</sup>, *U*<sub>*N*</sub> = (−1)<sup>*N*</sup> 2<sup>*N*</sup> *e*<sub>*N*</sub> has support in (*N*/2, *N*] and coordinatewise limit 0, yet *C*<sub>*N*</sub> = *P*<sub>*N*</sub> − (−1)<sup>*N*</sup> diverges). Centered states supported in (*N*/2, *N*] automatically satisfy ⟨*U*<sub>*N*</sub>, *a*⟩ → 0 by Lemma M.
4. Conversely every signed regrouping (with blocks grouped by release label *N* ≥ max supp) arises this way. It is a positive partition exactly when *U*<sub>*N*</sub> ∈ {0,1}<sup>*N*</sup>, *U*<sub>*N*</sub> ≤ *U*<sub>*N*−1</sub> + *e*<sub>*N*</sub>, and each *R*<sub>*N*</sub> ∈ {0,1}<sup>*N*</sup>.

*Proof.* (1) ⟨*R*<sub>*N*</sub>, *a*⟩ = ⟨*U*<sub>*N*−1</sub>, *a*⟩ + *a*<sub>*N*</sub> − ⟨*U*<sub>*N*</sub>, *a*⟩ ≡ *P*<sub>*N*−1</sub> + *a*<sub>*N*</sub> − *P*<sub>*N*</sub> = 0. (2) The sum telescopes: ∑<sub>*N*≤*T*</sub> *R*<sub>*N*</sub>(*m*) = [*m* ≤ *T*] − *U*<sub>*T*</sub>(*m*). (3) is the same telescoping applied to *a*. (4) Define *U*<sub>*N*</sub> from the blocks as above. The positive case is a direct reading: the weight +1 for each index is used once, so a released index never reopens. ∎

**Lemma H (hitting criterion; Paper proof).** For an odd prime *p* with *e* = *e*<sub>*p*</sub>(*N*) > 0, every open vector with ⟨*U*, *a*⟩ ≡ *P*<sub>*N*</sub> has support containing an index *m* with *p*<sup>*e*</sup> | *m*.

*Proof.* The *p*-part of *P*<sub>*N*</sub> has order *p*<sup>*e*</sup>. The *p*-part of ⟨*U*, *a*⟩ has order at most the largest order of a *g*<sub>*m*</sub> in its support. ∎

**Lemma M (automatic mass control; Paper proof).** If every nonzero coordinate *U*<sub>*N*</sub>(*m*) is a centered residue modulo odd(*m*), then |*U*<sub>*N*</sub>(*m*)| ≤ odd(*m*)/2, and so |⟨*U*<sub>*N*</sub>, *a*⟩| ≤ ∑<sub>*m* in the support</sub> 2<sup>−*m*</sup>/(2·2<sup>*s*(*m*)</sup>), which is below 2<sup>−(lowest support index − 1)</sup>.

*Proof.* |*U*(*m*)|*a*<sub>*m*</sub> ≤ (*o*/2)/(*o*·2<sup>*s*</sup>·2<sup>*m*</sup>) ≤ 2<sup>−*m*</sup>/2. Sum over *m* ≥ the lowest support index. ∎

**Proposition I (information invariance; Paper proof).** For every signed regrouping and every *N*, ⟨*U*<sub>*N*</sub>, *a*⟩ − *P*<sub>*N*</sub> ∈ *R*, so the odd part of the denominator of the unfinished aggregate equals that of *P*<sub>*N*</sub> exactly. By Phase 18 Theorem F5.3 with *s* = 1 (External input, Paper proof there), log den<sub>odd</sub> *P*<sub>*N*</sub> = (1 + *o*(1))*N*. Completed sums *C*<sub>*N*</sub> are dyadic rationals within 2<sup>−⌊*N*/2⌋</sup> of ln 2 when the support lies in (*N*/2, *N*] (Lemma M). They carry no odd denominator at all.

**Circularity principle (Paper proof, elementary).** Any regrouping into dyadic blocks produces dyadic completed sums that converge to the constant. They are binary truncations of the constant up to the unfinished mass. A regrouping can transport digit information only to the extent that the structure of its completed sums is known. Nothing in Track D supplies that structure for ln 2, and nothing here claims digit statistics.

## 3. The class-level window and the transducer for ln 2

### 3.1 Exact window (Theorem G)

**Theorem G (class-level window; Paper proof).** Fix a series ∑ *a*<sub>*m*</sub> of rationals, an integer *b* ≥ 2, *R* = ℤ[1/*b*] and classes in ℚ/*R*. For each prime *p* ∤ *b* let *f*<sub>*m*</sub>(*p*) be the *p*-adic order of the class of *a*<sub>*m*</sub>, and *e*<sub>*p*</sub>(*N*) that of *P*<sub>*N*</sub>. Let the minimum run over primes *p* ∤ *b* with *e*<sub>*p*</sub>(*N*) > 0, and put

```math
L(N) = \min_{p} \, \max \{ m \le N : f_m(p) \ge e_p(N) \} .
```

Then there is an integer vector *U* supported on [*L*(*N*), *N*] with ⟨*U*, *a*⟩ ≡ *P*<sub>*N*</sub> modulo *R*, and no integer vector supported on [*w*, *N*] with *w* > *L*(*N*) has that property. The vector can be chosen with |*U*(*m*)| ≤ ord(*g*<sub>*m*</sub>)/2.

*Proof.* Necessity is Lemma H. For sufficiency, the *p*-component of ℚ/*R* is the Prüfer group ℤ[1/*p*]/ℤ, which has exactly one subgroup of each order *p*<sup>*f*</sup>. So the *p*-part of the class of *P*<sub>*N*</sub> (order *p*<sup>*e*</sup>) lies in the cyclic subgroup generated by the *p*-part of any *g*<sub>*m*</sub> with *f*<sub>*m*</sub>(*p*) ≥ *e*. Pick such an index *m*<sub>*p*</sub> ≤ *N*, as large as possible. Write the *p*-part as *c*<sub>*p*</sub> times the *p*-part of *g*<sub>*m*<sub>*p*</sub></sub> and multiply *c*<sub>*p*</sub> by the cofactor (ord *g*<sub>*m*<sub>*p*</sub></sub>)/*p*<sup>*f*</sup> times its inverse modulo *p*<sup>*f*</sup>, which kills all other primary components of that term without changing the *p*-part. The sum over *p* of these vectors has the required class by the Chinese remainder theorem. Reduce coefficients modulo ord(*g*<sub>*m*</sub>) to centered residues. ∎

**Corollary G1 (ln 2; Paper proof).** For *a*<sub>*m*</sub> = 1/(*m*2<sup>*m*</sup>), *f*<sub>*m*</sub>(*p*) = *v*<sub>*p*</sub>(*m*) and the window is, with the minimum over odd primes *p* with *e*<sub>*p*</sub>(*N*) > 0,

```math
w(N) = \min_{p} \, q \lfloor N/q \rfloor, \qquad q = p^{e_p(N)} .
```

Moreover ⌊*N*/2⌋ + 1 ≤ *w*(*N*) ≤ *p*\*(*N*), where *p*\*(*N*) is the least prime above *N*/2.

*Proof.* The formula is Theorem G, since the largest *m* ≤ *N* with *p*<sup>*e*</sup> | *m* is *q*⌊*N*/*q*⌋. Every *q* ≤ *N* has *q*⌊*N*/*q*⌋ > *N*/2, which gives the lower bound. Every prime *p* in (*N*/2, *N*] is the only index below 2*p* with *p* in its denominator, so *e*<sub>*p*</sub>(*N*) = 1 and *q*⌊*N*/*q*⌋ = *p*. Such a prime exists in (*N*/2, *N*] by Bertrand's postulate. ∎

*Evidence:* Finite certificate. The window formula matches a brute-force search over supports for 1 ≤ *N* ≤ 200 and satisfies the two-sided bound for 3 ≤ *N* < 1500. Measured *w*(*N*)/*N* is between 0.501 and 0.540 for the sampled *N* from 50 to 1499.

**Corollary G2 (exact signed delay; Paper proof).** In every signed regrouping of ln 2, the index *p* (*p* an odd prime) is completed no earlier than cutoff 2*p*. The regrouping of Section 3.3 completes every index *m* at 2*m*. So the signed completion delay ratio is exactly 2 on the primes, and at most 2 for every index. No schedule of observation cutoffs can reduce it, since the statement is about every cutoff *N*.

*Proof.* Completion of *p* at cutoff *N* needs *w*(*N*) > *p*. Since *w*(*N*) ≤ *p*\*(*N*), this requires no prime in (*N*/2, *p*], so *N* ≥ 2*p*. At *N* = 2*p* the lower bound ⌊*N*/2⌋ + 1 = *p* + 1 > *p* works. ∎

### 3.2 Reconstruction of the earlier results

* **SY-15, ln 2 half (Phase 18).** All Taylor terms partition into finite positive dyadic groups. On the ray {3·2<sup>*j*</sup>}, two terms have a dyadic sum exactly when *j* + 3·2<sup>*j*</sup> and *j*′ + 3·2<sup>*j*′</sup> differ by an odd number. The script checks this criterion for 0 ≤ *j* < *j*′ ≤ 6 and the value *a*<sub>3</sub> + *a*<sub>12</sub> = 683/2<sup>14</sup> (Finite certificate).
* **OP-19 (Phase 19).** The earliest positive group containing *a*<sub>*p*</sub> has largest index *p*·*k*(*p*), with *k*(*p*) the first *k* for which a subset of the residues 1/(*j*2<sup>*j*</sup>), *j* ≤ *k*, containing *j* = 1, sums to zero modulo *p*. The script recomputes *k*(*p*) for every odd prime 5 ≤ *p* ≤ 3000 by an exact bitmask search. It reproduces *k*(5) = 2, *k*(13) = 3, *k*(11) = *k*(41) = 4, *k*(7) = 6, checks *k*(*p*) ≤ *p* − 1 and the square-root bound *k*(*p*) ≤ ⌈3√(4*p* − 3)⌉ for *p* ≥ 41 (Finite certificate). It replays the Phase 19 group {3, 6, 7, 15, 21, 35, 42} for *p* = 7, with sum 399245531709/2<sup>43</sup>.
* **SY-10 (Phase 18).** For positive groups the largest index *M* containing *p* satisfies lim inf *M*/(*p* log *p*) ≥ 1/(1 + log 2), and at cutoff *N* at least a constant times *N* log log *N*/log *N* indices lie in unfinished groups. This is External input here. I use it only as a lower bound for positive partitions.
* **OP-13 (Phase 19).** The ray residue recursion *r*<sub>*j*+1</sub> = 2<sup>*d*2<sup>*j*</sup>+1</sup>*r*<sub>*j*</sub> + 1 (mod *d*), *r*<sub>0</sub> = 1. Replayed: *d* = 3 gives 1, 2, 2, 2, …; *d* = 5 gives zero residue exactly at *j* ≡ 1 (mod 4) (Finite certificate). This is the state of the transducer below.
* **OP-22 (Phase 19).** The telescoping product ∏<sub>*j*≤*J*</sub>(1 + 2<sup>−2<sup>*j*</sup></sup>) = (1 − 2<sup>−2<sup>*J*+1</sup></sup>)/(1 − 1/2) is replayed for *J* ≤ 10. The ray decomposition below is the same dyadic-level structure *H*(*x*) = ∑<sub>*j*</sub> *x*<sup>2<sup>*j*</sup></sup> applied index by index; I do not claim a new bound on the moving-tail obstruction of OP-22.

### 3.3 The ray transducer (Theorem B2)

Fix an odd *d* ≥ 3. Let *u*<sub>0</sub> = 1 and, for *j* ≥ 0, let *u*<sub>*j*+1</sub> be the representative in (−*d*/2, *d*/2] of the following residue:

```math
u_{j+1} \equiv 2^{d 2^j + 1} u_j + 1 \pmod d .
```

The case *d* = 1 is separate: every term *a*<sub>2<sup>*J*</sup></sub> (*J* ≥ 0) is dyadic and is a singleton block of weight 1. Set *m*<sub>*j*</sub> = *d*2<sup>*j*</sup>. For odd *d* ≥ 3 and *J* ≥ 1 define the two-term block

```math
G(d,J) = u_{J-1} \, e_{m_{J-1}} + (1 - u_J) \, e_{m_J} .
```

**Theorem B2 (ray transducer; Paper proof).**

1. ⟨*G*(*d*, *J*), *a*⟩ ∈ *R* for every odd *d* ≥ 3 and every *J* ≥ 1.
2. Together with the singleton blocks *e*(2<sup>*J*</sup>), the blocks *G*(*d*, *J*) have total weight exactly 1 on every index.
3. The open vector at cutoff *N* is *U*<sub>*N*</sub>(*m*) = *u*<sub>*J*</sub>(*d*) when *m* = *d*2<sup>*J*</sup> is the top of its ray (*N*/2 < *m* ≤ *N*), and 0 elsewhere. Its support lies in (*N*/2, *N*]. Every index *m* completes **by** index 2*m* (sharp on odd primes *m* = *p*, where *u*<sub>0</sub> = 1 forces *G*(*p*, 1) to carry index 2*p*; individual even indices can complete earlier when *u*<sub>*J*</sub> = 0, e.g. *u*<sub>1</sub>(5) = 0 at *m* = 10).
4. |*U*<sub>*N*</sub>(*m*)| ≤ (*d* − 1)/2, block coefficients have absolute value at most (*d* + 1)/2, and |⟨*U*<sub>*N*</sub>, *a*⟩| < 2<sup>−⌊*N*/2⌋</sup>.
5. For every *d* the sequence (*u*<sub>*J*</sub>) is eventually periodic, with preperiod plus period at most *d*·ord<sub>*d*</sub>(2).

*Proof.* (1) With *t* = *m*<sub>*J*−1</sub> = *d*2<sup>*J*−1</sup> the value is [2<sup>*t*+1</sup>*u*<sub>*J*−1</sub> + 1 − *u*<sub>*J*</sub>]/(*d*2<sup>*J*+2*t*</sup>). The recursion gives 2<sup>*t*+1</sup>*u*<sub>*J*−1</sub> + 1 ≡ *u*<sub>*J*</sub> (mod *d*), so *d* divides the numerator. (2) Index *m*<sub>*J*</sub> has weight 1 − *u*<sub>*J*</sub> in *G*(*d*, *J*) and weight *u*<sub>*J*</sub> in *G*(*d*, *J* + 1), total 1. The first index *m*<sub>0</sub> = *d* has weight *u*<sub>0</sub> = 1 in *G*(*d*, 1) only. (3) This is Theorem A1 applied to the stated vectors: the class of the ray sum up to the top *m*<sub>*J*</sub> is *u*<sub>*J*</sub>*g*(*m*<sub>*J*</sub>) by the same recursion, and distinct rays add independently modulo *R*. (4) Lemma M, and the centered residues. (5) The multiplier 2<sup>*d*2<sup>*j*</sup>+1</sup> mod *d* depends only on 2<sup>*j*</sup> modulo ord<sub>*d*</sub>(2), which is eventually periodic in *j*. The pair (*u*<sub>*j*</sub>, 2<sup>*j*</sup> mod ord<sub>*d*</sub>(2)) takes at most *d*·ord<sub>*d*</sub>(2) values, so pigeonhole applies. ∎

*Evidence.* Finite certificate: 384 blocks up to *m* ≤ 256 all have dyadic sums and unit total weight, heights at most (*d* − 1)/2; open states for 1 ≤ *N* ≤ 160 have support in (*N*/2, *N*], dyadic completed sums, mass below 2<sup>−⌊*N*/2⌋</sup>, and *v*<sub>*p*</sub>(den *U*<sub>*N*</sub>) = *v*<sub>*p*</sub>(den *P*<sub>*N*</sub>) for *N* ≤ 120. Eventual periodicity of the rule is verified for every odd *d* ≤ 101 (maximum preperiod 4, maximum period 820).

This is a **recursive multi-scale rule valid at every sufficiently large scale**: at every scale the block at cutoff *N* = *d*2<sup>*J*</sup> is the two-term block *G*(*d*, *J*), computed by one finite automaton per *d*. It is not uniform in *d*, since each *d* has its own modulus. This answers the Track D request for a recursively generated rule, at the price of heights that grow with *d*.

### 3.4 Group diameter (Theorem D1)

**Theorem D1 (Paper proof).** Let *p* be an odd prime and consider any signed regrouping of ln 2.

1. Some block *G* containing index *p* with coefficient *c*<sub>*p*</sub> ≢ 0 (mod *p*) also contains an index *j*·*p* with *j* ≥ 2. So its largest index is at least 2*p* and its smallest at most *p*, and the max/min ratio is at least 2.
2. Transducer blocks have ratio exactly 2 and meet at most two consecutive dyadic shells. So the optimal worst-case ratio is 2.
3. For positive partitions the largest index in the block containing *p* is at least *p*·*k*(*p*). So the ratio is unbounded (SY-10; External input) and the dyadic lag is at least ⌊log<sub>2</sub> *k*(*p*)⌋.
4. **No shell-confined regrouping.** For every real *r* > 1 there is no regrouping, signed or positive, in which every block containing a prime index lies inside a single shell [*r*<sup>*k*</sup>, *r*<sup>*k*+1</sup>) for all large *k*.

*Proof.* (1) The weights of the index *p* over all blocks sum to 1, so some block has *c*<sub>*p*</sub> ≢ 0 (mod *p*). If that block contained no multiple *j p* with *j* ≥ 2, its only term with *p* in the denominator would be *c*<sub>*p*</sub>*a*<sub>*p*</sub>, of *p*-adic valuation −1, and the block sum could not lie in *R*. (4) Fix *r* > 1 and let *k* be large. Choose a prime *p* in [*r*<sup>*k*+1</sup>/2, *r*<sup>*k*+1</sup>) ∩ [*r*<sup>*k*</sup>, *r*<sup>*k*+1</sup>). For *r* ≥ 2 Bertrand's postulate with *n* = ⌈*r*<sup>*k*+1</sup>⌉ − 1 gives *p* ∈ (*n*/2, *n*], so 2*p* ≥ *n* + 1 ≥ *r*<sup>*k*+1</sup>. For 1 < *r* < 2 the prime number theorem (External input) gives a prime in [*r*<sup>*k*</sup>, *r*<sup>*k*+1</sup>) for large *k*, and then 2*p* ≥ 2*r*<sup>*k*</sup> > *r*<sup>*k*+1</sup>. In both cases the block of (1) contains an index ≥ 2*p* outside the shell of *p*. ∎

*Evidence for (3).* Finite certificate: dyadic shell lag of the earliest positive group, lag = ⌊log<sub>2</sub>(*p k*(*p*))⌋ − ⌊log<sub>2</sub> *p*⌋, has histogram {1: 1, 2: 23, 3: 244, 4: 160} for 5 ≤ *p* ≤ 3000, and is at least max(1, ⌊log<sub>2</sub> *k*(*p*)⌋) (script Part 2). The unboundedness for large *p* rests on OP-19: *k*(*p*) ≥ (1 − *o*(1)) log<sub>2</sub> *p* outside a relative-density-zero set of primes (External input).

### 3.5 Sparse open states and the unfinished-set separation (Theorem B6)

The transducer has support of size about *N*/2 at cutoff *N*. Theorem G allows far fewer open indices, since the windows only need one index *m*<sub>*p*</sub> per prime.

**Theorem B6 (sparse states; Paper proof for the upper bound and for the lower bound, with the stated input).**

1. *Upper bound.* For every *T* there is an open vector *U*<sub>*T*</sub> with class *P*<sub>*T*</sub>, support in (*T*/2, *T*], support size at most #{odd primes *p* : *e*<sub>*p*</sub>(*T*) ≥ 1} ≤ π(*T*) − 1, and heights at most odd(*m*)/2. The associated releases *R*<sub>*N*</sub> = *U*<sub>*N*−1</sub> + *e*<sub>*N*</sub> − *U*<sub>*N*</sub> have dyadic sums, total weight 1 on every index, and completion index at most 2*m*. The unfinished set at cutoff *N*, defined as the support of *U*<sub>*N*</sub>, therefore has at most π(*N*) − 1 indices.
2. *Lower bound.* Any signed regrouping has at least #{*p* > √*N* : *e*<sub>*p*</sub>(*N*) = 1} indices in the support of *U*<sub>*N*</sub>. This is (1 − *o*(1))π(*N*) (uses the prime number theorem, External input).

So the minimum unfinished support is (1 + *o*(1))π(*N*) ~ *N*/log *N* (and at most π(*N*) − 1 for every *N*), while the registered positive lower bound is a positive constant times *N* log log *N*/log *N* (SY-10, External input). The gap is a factor of log log *N* in the lower bounds. A matching positive upper bound is not claimed.

*Proof.* (1) Apply Theorem G with *m*<sub>*p*</sub> = *q*⌊*T*/*q*⌋ ∈ (*T*/2, *T*] for each odd prime power *q* = *p*<sup>*e*</sup> with *e* = *e*<sub>*p*</sub>(*T*). Use the CRT combination of Theorem G, isolating the *p*-primary contribution at *m*<sub>*p*</sub> for each demanded odd prime *p*, then center the combined coefficient at each index. For actual-index release (per Phase 39 Stage 0 audit), if *U*<sub>*N*</sub>(*N*) = 1 then every odd prime dividing *N* must have sent its demanded primary component to *N*, which agrees with that of *a*<sub>*N*</sub> and forces the corresponding primary component of *P*<sub>*N*−1</sub> to vanish while all primes coprime to *N* keep their component and latest index, giving *U*<sub>*N*</sub> = *U*<sub>*N*−1</sub> + *e*<sub>*N*</sub> and *R*<sub>*N*</sub> = 0; whenever *U*<sub>*N*</sub>(*N*) ≠ 1, any nonzero *R*<sub>*N*</sub> contains index *N*. Define the releases through Theorem A1; the multiplicity identity holds because every coordinate of *U*<sub>*N*</sub> vanishes once *N* ≥ 2*m*, since the support lies above *N*/2.

(2) A prime *p* > √*N* has *p*² > *N*, so an index *m* ≤ *N* has at most one prime factor above √*N*. By Lemma H each such *p* with *e*<sub>*p*</sub>(*N*) = 1 needs an index of its own in the support. It remains to count the exceptions. For *p* > √*N* let *J* = ⌊*N*/*p*⌋ < *p*. Then *e*<sub>*p*</sub>(*N*) = 0 exactly when *S*<sub>*J*</sub> = ∑<sub>*j*≤*J*</sub> 2<sup>−*j*</sup>/*j* ≡ 0 (mod *p*), because 2<sup>*j p*</sup> ≡ 2<sup>*j*</sup> modulo *p*. Write *S*<sub>*J*</sub> = *n*<sub>*J*</sub>/(2<sup>*J*</sup> lcm(1, …, *J*)) with *n*<sub>*J*</sub> a positive integer at most 2<sup>*J*</sup> lcm(1, …, *J*) ≤ 8<sup>*J*</sup>. A prime *p* > *J* divides *S*<sub>*J*</sub> in this sense only if *p* | *n*<sub>*J*</sub>, so at most *J* log 8/log(*N*/(*J* + 1)) primes of size about *N*/*J* are exceptional. For *J* ≤ *J*<sub>0</sub> = √*N*/log *N* this is *O*(*J*/log *N*), and summing gives *O*(*J*<sub>0</sub>²/log *N*) = *O*(*N*/log<sup>3</sup>*N*) = *o*(π(*N*)) exceptions. The primes with *J* > *J*<sub>0</sub> are at most *N*/*J*<sub>0</sub> = √*N* log *N*, which is also *o*(π(*N*)). ∎

*Evidence.* Finite certificate: sparse states built for 1 ≤ *T* ≤ 160 solve *P*<sub>*T*</sub> ≡ ⟨*U*<sub>*T*</sub>, *a*⟩ with support in (*T*/2, *T*], and the script asserts lower bound ≤ support ≤ #{primes with *e*<sub>*p*</sub> > 0} for 4 ≤ *T* ≤ 160. The support equals the number of odd primes ≤ *T* in the tested range, for example 36 at *T* = 160, against the lower bound 32 and the transducer's 76. The sparse regrouping has total weight 1 on every index *m* ≤ 80 with completion index at most 2*m*. At each cutoff *N* ≤ 80 the script asserts the weaker bound "at most the number of odd prime powers ≤ *N*"; the printed table also shows at most the number of odd primes ≤ *N*.

Sparse states trade block size for support. The releases *U*<sub>*N*−1</sub> + *e*<sub>*N*</sub> − *U*<sub>*N*</sub> compare two unrelated sparse states, so a block can involve up to about 2π(*N*) indices with coefficients up to odd(*m*)/2. The transducer has two-term blocks and a wider support. Both complete every index *m* by cutoff 2*m*.

## 4. Universal relations and heights

Let *q*<sub>*p*</sub>(2) = (2<sup>*p*−1</sup> − 1)/*p* be the Fermat quotient.

**Proposition U (universal relations; Paper proof).**

1. *a*<sub>*p*</sub> − 4*a*<sub>2*p*</sub> = *q*<sub>*p*</sub>(2)/2<sup>2*p*−1</sup> ∈ *R* for every odd prime *p*. More generally *j a*<sub>*jp*</sub> − 2(*j* + 1)*a*<sub>(*j*+1)*p*</sub> = *q*<sub>*p*</sub>(2)/2<sup>(*j*+1)*p*−1</sup>.
2. *a*<sub>*p*</sub> − 3*a*<sub>2*p*</sub> − 3*a*<sub>3*p*</sub> ∈ *R* for every odd prime *p* (value 17/512 at *p* = 3).

*Proof.* (1) *j a*<sub>*jp*</sub> = 1/(*p*2<sup>*jp*</sup>) and 2(*j* + 1)*a*<sub>(*j*+1)*p*</sub> = 2/(*p*2<sup>(*j*+1)*p*</sup>), so the difference is (2<sup>*p*</sup> − 2)/(*p*2<sup>(*j*+1)*p*</sup>) = 2*q*<sub>*p*</sub>(2)/2<sup>(*j*+1)*p*</sup>. (2) The numerator in 1/(*p*2<sup>3*p*</sup>) is 2<sup>2*p*</sup> − (3/2)2<sup>*p*</sup> − 1, which is divisible by *p* since 2<sup>*p*</sup> ≡ 2 gives 4 − 3 − 1 = 0, and for *p* = 3 the value is computed directly. ∎

These relations are *local certificates*. A global regrouping needs them composed into a decomposition of the all-ones vector, which is what the transducer does. Heights: the exhaustive search over small boxes finds no integer relation ∑ *c*<sub>*j*</sub>/(*j*2<sup>*j*</sup>) = 0 with *c*<sub>1</sub> ≠ 0, |*c*<sub>*j*</sub>| ≤ 2 and support in [1, 14] (Finite certificate). The minimal height on support {1, 2} is 4 and on {1, 2, 3} is 3.

*Local delays (Finite certificate).* For 41 ≤ *p* ≤ 400 the positive local delay *k*(*p*) has mean 8.14 and maximum 11. With height ≤ 3 the p-local group size is 3 for every prime in range, via (1, −3, −3); with height ≤ 2 it ranges over {4, 5}; with height ≤ 1 over {4, …, 8}. The height spectrum of the p-local relations is the finite shadow of the fact that a larger coefficient budget buys a shorter block.

## 5. Factorial series

For *e* = ∑ 1/*n*! and 1/*e* = ∑ (−1)<sup>*n*</sup>/*n*!, the class of 1/*n*! has order odd(*n*!), and these orders are nested.

**Theorem F0 (SY-15 preserved; External input and Finite certificate).** No finite subset of the terms of *e* with maximal index ≥ 3 has a dyadic sum (Phase 18 Theorem F5.2, whose proof splits on whether *M* has an odd prime divisor or equals 2<sup>*r*</sup>). Replayed: all 65,528 subsets of {0, …, 15} with maximum ≥ 3 have nondyadic sums (Finite certificate).

**Theorem F1 (height obstruction for signed blocks; Paper proof).** If ∑<sub>*n*≤*M*</sub> *c*<sub>*n*</sub>/*n*! ∈ *R* with *c*<sub>*M*</sub> ≠ 0, then odd(*M*) divides *c*<sub>*M*</sub>.

*Proof.* Multiply by *M*!. Every term with *n* < *M* has *M*!/*n*! divisible by *M*, so modulo odd(*M*) the total is *c*<sub>*M*</sub>. It must vanish modulo odd(*M*!), hence modulo odd(*M*). ∎

*Consequences.* A block with unit coefficients can only have *M* a power of 2. For *e* this is excluded for *M* ≥ 3 by F0. Signed blocks with larger coefficients exist: the signed spectra computed by exhaustive search (Finite certificate, maximal index *M* ≤ 16, or *M* ≤ 14 for height 3 where noted) are: *M* ∈ {4} for height 1; {4, 8} for height 2; {3, 4, 6, 8, 12} for height 3 with *M* ≤ 14; *M* = 16 needs height at least 3 (none at height 2, one at height 3). The necessary condition odd(*M*) | *c*<sub>*M*</sub> is verified on every solution found. So SY-15 is a low-height phenomenon: it says nothing about blocks with coefficients of size about odd(*M*).

**1/*e* (Paper proof — completely closed for all *M* ≥ 3; upgraded per `R4-Sol` D4).** Let *G* be a finite set of indices with maximum *M* ≥ 3 and ∑<sub>*n*∈*G*</sub> (−1)<sup>*n*</sup>/*n*! ∈ *R*. By Theorem F1, *M* = 2<sup>*r*</sup> with *r* ≥ 2, and *p* | *M* − 1 forces *M* − 1 ∈ *G* (otherwise multiplying by *M*! leaves residue ≡ 1 mod *p*). Now multiply ∑<sub>*n*∈*G*</sub> (−1)<sup>*n*</sup>/*n*! by *M*(*M* − 2)!: the pair {*M* − 1, *M*} contributes −*M*/(*M* − 1) + 1/(*M* − 1) = −1, index *M* − 2 contributes *M* if present (and 0 otherwise), and every earlier index *k* ≤ *M* − 3 contributes a multiple of *M*(*M* − 2). Hence modulo odd(*M* − 2), the numerator is congruent to −1 (if *M* − 2 ∉ *G*) or *M* − 1 ≡ 1 (if *M* − 2 ∈ *G*). For *M* = 2<sup>*r*</sup> ≥ 8, odd(*M* − 2) = 2<sup>*r*−1</sup> − 1 ≥ 3, so neither −1 nor +1 vanishes modulo odd(*M* − 2)! Therefore **no dyadic subset exists for any *M* ≥ 8**, and `{3, 4}` (with arbitrary subsets of `{0, 1, 2}` adjoined, giving 8 subsets total) is the **unique** nonempty dyadic subset of indices ≥ 3 for 1/*e*! (Confirmed by exhaustive search through *M* = 20.)

**Alternative representations of *e* (Finite certificate).** The series ∑ (3 − 4*n*²)/(2*n* + 1)! (Brothers) and ∑ 2(*n* + 1)/(2*n* + 1)! (both equal to *e*), the even and odd halves cosh 1 and sinh 1, and cos 1 have no dyadic subset of terms with index ≤ 8. The series ∑ (*n* + 1)/*n*! = 2*e* has only {3, 4} (4/3! + 5/4! = 7/8). So the obstruction is not an artifact of the representation, within this finite range. No theorem is claimed for these families.

**Signed evasion is circular (Paper proof + Finite certificate).** Let *s*<sub>*N*</sub> = *N*! ∑<sub>*n*≤*N*</sub> 1/*n*! = ⌊*e N*!⌋ and let *u*<sub>*N*</sub> be the centered residue of *s*<sub>*N*</sub> modulo odd(*N*!). Set *U*<sub>*N*</sub> = *u*<sub>*N*</sub>*e*(*N*). Then *R*<sub>*N*</sub> = *u*<sub>*N*−1</sub>*e*(*N* − 1) + (1 − *u*<sub>*N*</sub>)*e*(*N*) has dyadic sum, because *s*<sub>*N*</sub> = *N s*<sub>*N*−1</sub> + 1. Every index *n* ≤ 59 has total weight 1 (Finite certificate), the open mass is at most 2<sup>−(*v*<sub>2</sub>(*N*!)+1)</sup>, and the completed sums are (*s*<sub>*N*</sub> − *u*<sub>*N*</sub>)/*N*!, a dyadic rational with denominator 2<sup>*v*<sub>2</sub>(*N*!)</sup>. The height |*u*<sub>*N*</sub>| is of the size of odd(*N*!) (for example 215 bits at *N* = 60 against 217 for odd(60!)). The class-level optimal window of *e* is the single index *N* (Finite certificate for 3 ≤ *N* ≤ 40; it follows from the nesting of the orders odd(*n*!)). Thus the signed regrouping removes the SY-15 obstruction by paying a height that makes the completed sums binary truncations of *e*. By the circularity principle this carries no digit information.

## 6. BBP series for π

The BBP series is π = ∑<sub>*k*≥0</sub> 16<sup>−*k*</sup>(4/(8*k*+1) − 2/(8*k*+4) − 1/(8*k*+5) − 1/(8*k*+6)). Treat each bracket as one block indexed by *k*, with classes in ℚ/ℤ[1/2].

* **Two-slot structure (Finite certificate, odd *d* < 1000).** Every odd *d* is the odd part of exactly two denominators: slot 4 (8*k*+4) always, plus slot 1, slot 5 or slot 6 according as *d* ≡ 1 (mod 8), *d* ≡ 5 (mod 8) or *d* ≡ 3 (mod 4).
* **The two slots of a prime do not cancel (Finite certificate, *p* ≤ 600).** The sum of the two BBP slots of any odd prime *p* ≤ 600 keeps *p* in its denominator (Phase 18 F5, replayed).
* **Window (Finite certificate and Paper proof of the upper bound).** For cutoff *N* ≥ 5, let *p*<sub>+</sub> be the least prime ≡ 1 (mod 8) above 2*N* + 1. Then *p*<sub>+</sub> has only its slot-1 term inside the first *N* blocks (the slot-4 term sits at *k* = (*p*<sub>+</sub> − 1)/2 > *N*), so by Lemma H the window starts at or below (*p*<sub>+</sub> − 1)/8. The script verifies this for 5 ≤ *N* ≤ 150 and measures *w*(*N*)/*N* ∈ [0.244, 0.285] for 40 ≤ *N* ≤ 150. So the BBP block delay ratio is about 4 in block index, against 2 for the Taylor series of ln 2. The lower bound on the window (that it cannot be much above *N*/4) is a measurement, not a proof.

## 7. Vacca series and harmonic dyadic shells for γ

Vacca's series is γ = ∑<sub>*k*≥2</sub> (−1)<sup>*k*</sup> ⌊log<sub>2</sub> *k*⌋/*k*. On the dyadic shell [2<sup>*m*</sup>, 2<sup>*m*+1</sup>) the weight is constant, equal to *m*.

**Proposition V (shell identity; Paper proof).** With *H*<sub>*n*</sub> the harmonic numbers,

```math
\sum_{k=2^m}^{2^{m+1}-1} \frac{(-1)^k}{k} = 2H_{2^m-1} - H_{2^{m-1}-1} - H_{2^{m+1}-1} .
```

*Proof.* The even terms *k* = 2*j* with 2<sup>*m*−1</sup> ≤ *j* ≤ 2<sup>*m*</sup> − 1 sum to ½(*H*(2<sup>*m*</sup> − 1) − *H*(2<sup>*m*−1</sup> − 1)). The alternating sum is twice the even sum minus the plain sum *H*(2<sup>*m*+1</sup> − 1) − *H*(2<sup>*m*</sup> − 1). ∎

*Evidence.* Finite certificate for 1 ≤ *m* ≤ 9. The same range checks the harmonic shell form *H*(2<sup>*M*</sup>) = 1 + ∑<sub>*m*<*M*</sub> (*H*(2<sup>*m*+1</sup>) − *H*(2<sup>*m*</sup>)), whence γ = 1 + ∑<sub>*m*≥0</sub> (*h*<sub>*m*</sub> − ln 2) with *h*<sub>*m*</sub> = ∑<sub>2<sup>*m*</sup><*k*≤2<sup>*m*+1</sup></sub> 1/*k*. Each shell contains every prime *p* in its range exactly once (2*p* lies in the next shell), so the shell sum carries those *p*-poles and cannot be closed shell by shell. The same obstruction as Theorem D1 applies.

**Weight-gap anomaly (Paper proof of the identity, Finite certificate for the window).** The class of a Vacca term is the class of ⌊log<sub>2</sub> *k*⌋/*k*. A prime power *q* = 7<sup>2</sup> is a pole of order two at *k* only when 49 | *k* and 7 ∤ ⌊log<sub>2</sub> *k*⌋. The weights ⌊log<sub>2</sub> *k*⌋ equal 7 on [128, 255] (and 7 | 7). Consequently the only indices *k* < 600 with a pole of order two at 7 are 49, 98, 294, 343, 392, 441. So the class-level window equals 98 for 194 ≤ *N* ≤ 293: one of *k* ∈ {49, 98} stays open until *k* = 294, a delay ratio 3. Over 40 ≤ *N* ≤ 320 the class-level window ratio *w*(*N*)/*N* is between 0.334 and 0.575 (Finite certificate). Thus a variable weight can enlarge the delay beyond the ratio 2 of the constant-weight series. The upper bound 2 of Corollary G2 does not transfer to Vacca.

## 8. Lambert series

Let *E*(*Q*) = ∑<sub>*n*≥1</sub> 1/(*Q*<sup>*n*</sup> − 1) = ∑<sub>*m*≥1</sub> τ(*m*)*Q*<sup>−*m*</sup>, and *E*<sub>+</sub>(*Q*) = *E*(*Q*) − 2*E*(*Q*<sup>2</sup>).

**Proposition L1 (2-adic level decomposition; Paper proof).** Write *m* = 2<sup>*a*</sup>*o* with *o* odd. Then τ(*m*) = (*a* + 1)τ(*o*), and the coefficient of *E*<sub>+</sub> is τ(*m*) − 2τ(*m*/2) = (1 − *a*)τ(*o*) (zero when *a* = 1, negative when *a* ≥ 2). With *W*<sub>0</sub>(*x*) = ∑<sub>*o* odd</sub> τ(*o*)*x*<sup>−*o*</sup>,

```math
E(Q) = \sum_{a \ge 0} (a+1) \, W_0\!\left(Q^{2^a}\right), \qquad E_+(Q) = \sum_{a \ge 0} (1-a) \, W_0\!\left(Q^{2^a}\right),
```

and *E*<sub>+</sub> = 2*E*<sub>odd</sub> − *E* coefficientwise, where *E*<sub>odd</sub> has coefficient τ(odd part of *m*). ∎ *Evidence:* Finite certificate for *n* ≤ 4096.

**Shell sums (Finite certificate, *s* ≤ 15).** ∑<sub>2<sup>*s*</sup>≤*n*<2<sup>*s*+1</sup></sub> τ(*n*) = *D*(2<sup>*s*+1</sup> − 1) − *D*(2<sup>*s*</sup> − 1) with *D* given by the hyperbola identity *D*(*x*) = 2∑<sub>*k*≤√*x*</sub> ⌊*x*/*k*⌋ − ⌊√*x*⌋².

**Theorem L2 (carry-free digits; Paper proof, with Finite certificates).** For *Q* = 2<sup>*k*</sup>, *k* ≥ 5, the base-*Q* digit of *E*(*Q*) in position *n* equals τ(*n*) for every *n* ≤ 2<sup>2*k*−4</sup>.

*Proof.* For *n* ≤ *n*<sub>0</sub> = 2<sup>2*k*−4</sup>, τ(*n*) ≤ 2√*n* ≤ 2<sup>*k*−1</sup> < *Q*. The tail ∑<sub>*n*>*n*<sub>0</sub></sub> τ(*n*)*Q*<sup>−*n*</sup> is at most *Q*<sup>−*n*<sub>0</sub></sup> times ∑<sub>*j*≥1</sub> 2√(*n*<sub>0</sub> + *j*) *Q*<sup>−*j*</sup>, which is below 1 (its first term is about 1/2). So the truncated sum is the base-*Q* expansion through position *n*<sub>0</sub>. ∎

*Evidence.* Exact enclosure for *k* = 5, 6, 7 (*n* ≤ 64, 256, 1024). For *k* = 3 the first digit not equal to τ(*n*) is at *n* = 23, a carry from τ(24) = 8 (Finite certificate). Within that range, any regrouping into shells is carry-free and so changes nothing in the digit string. I claim no statement about the tail.

## 9. Selective prime retention

Let *P* be a finite set of odd primes. Replace *R* by *R*<sub>*P*</sub> = ℤ[1/(2∏*P*)] and require block sums in *R*<sub>*P*</sub>. The odd part of the ray index is replaced by *d*′, the part of *d* coprime to *P*.

* **Protected windows (Paper proof).** The window *w*<sub>*P*</sub>(*N*) = min over primes *p* ∉ *P* of *q*⌊*N*/*q*⌋ is at least *w*(*N*) since the minimum is over fewer primes. This is a trivial monotonicity. The script verifies the formula against brute force for *N* ≤ 120 and *w*<sub>*P*</sub> ≥ *w* for 3 ≤ *N* ≤ 200 (Finite certificate), with strict gain at 15 values of *N* for *P* = {3}, 8 for {5} and 23 for {3, 5}.
* **Transducer with protection (Paper proof, Finite certificate).** Run Theorem B2 with modulus *d*′ in place of *d*. All block sums lie in *R*<sub>*P*</sub>, the multiplicity identity holds, and the maximal height is 112 (for *P* = ∅ and {3}) or 107 (for {5}, {3, 5}, {3, 5, 7}) over *m* ≤ 256 (Finite certificate for each *P*).
* **Stoneham-type singleton component (Paper proof).** For *P* = {3}, every term *a*<sub>*m*</sub> with *m* = 3<sup>*a*</sup>2<sup>*s*</sup> has denominator 2 and 3 only, so *d*′ = 1, *u* = 0 and the term is a singleton block of weight 1. The sum over *m* in the multiplicative semigroup ⟨2, 3⟩ is therefore a union of singleton blocks. It is a "Stoneham-type" component: a series with denominators of the form 2<sup>*x*</sup>3<sup>*y*</sup>, retained whole. Its normality is External input only (Paper II, as recorded in `notes/phase18/classical.md`); I do not re-prove it.
* **Information cost (Finite certificate).** At *N* = 100, 300, 1000 the odd denominator of *P*<sub>*N*</sub> has 130, 418, 1424 bits, and its {3, 5, 7}-part has 17, 19, 28 bits. Retaining a finite prime set is cheap in information: roughly logarithmically many bits against about *N* in total.
* **Shell anatomy for *P* = {3} (Finite certificate, a measurement).** For the dyadic shells [2<sup>*t*</sup>, 2<sup>*t*+1</sup>) with *t* = 4, …, 9, classify each index by its own ray state. The number of protected indices (those with *d*′ = 1) is 4, 4, 5, 6, 6, 7; the number of other indices with state zero is 0, 0, 5, 5, 2, 10; and the number with nonzero state is 12, 28, 54, 117, 248, 495.

## 10. Observation schedules, clocks and unfinished information

The question of Track D6/D7 is whether a different schedule of observation cutoffs, shell-boundary clocks or bounded-information aggregates can mitigate the completion-delay cost.

**Theorem S (no schedule helps; Paper proof).** For every set of observation cutoffs, the open support at a cutoff *N* reaches down to *p*\*(*N*) ≤ (1/2 + *o*(1))*N* in every signed regrouping (Corollary G1, with the prime number theorem as External input for the size of *p*\*). So at every cutoff the unfinished aggregate is supported on indices of size at least about *N*/2. A schedule changes which cutoffs are examined, not this inequality. Therefore (a) the signed delay ratio is 2 for every schedule; (b) the unfinished aggregate at every original cutoff has the full odd denominator of *P*<sub>*N*</sub> (Proposition I), about *N* bits, so no regrouping and no schedule replaces it by bounded information.

What schedules do change is the *number of shell boundaries* the delay spans. Define the signed lag at boundary *N*<sub>*t*</sub> as the least *L* ≥ 1 with *w*(*N*<sub>*t*</sub>) > *N*<sub>*t*−*L*</sub>, that is, the number of shells meeting the open support, and the positive lag lower bound as the number of further boundaries before the cutoff *p k*(*p*) for a prime *p* in the latest shell (table values `None` mean the cutoff exceeds the tabulated range of *k*(*p*)). Finite measurements from the script:

| Schedule | signed lag (first values) | positive lag lower bound (first values) |
|---|---|---|
| dyadic 2<sup>*t*</sup> | 1, 1, 1, 1, … | 3, 2, 3, 3, then beyond table |
| ratio 3/2 | 1, 2, 2, 2, 2, … | 5, 4, 4, 4, 6, 6, 6, then beyond table |
| ratio 3 | 1, 1, 1, … | 2, 2, 2, then beyond table |
| polynomial *t*² | 1, 2, 2, 2, 3, 2, 3, 3, 4, 4, … | 4, 3, 6, 9, 12, 15, 16, 20, 24, 24, … |
| factorial *t*! | 1, 1, 1 | 1, then beyond table |
| variable ratio *N*·bitlength(*N*) | 1, 1, 1 | 2, then beyond table |
| consecutive primes | 1, 2, 3, 4, 4, 4, 5, 5, … | 10, 7, 17, 17, then beyond table |

These are measurements of tabulated ranges. They show that a sparse schedule (ratio at least 2) keeps the signed lag at one shell, while the positive lag lower bound grows. They are not asymptotic statements for the positive partition beyond the registered SY-10 bound.

**Bounded-information aggregate (Paper proof, elementary).** The unfinished aggregate at the *original* cutoff *N* is ⟨*U*<sub>*N*</sub>, *a*⟩, which has the full odd denominator of *P*<sub>*N*</sub>. Its real size is below 2<sup>−⌊*N*/2⌋</sup>. One can define a different object, for example the completed sum at cutoff *N* plus a rounded unfinished term, that has bounded information. That object is a dyadic rational. It is a different truncation of the constant, not the unfinished aggregate at cutoff *N*, and it is the circular object of Section 2. So bounded-information aggregates do not mitigate the delay; they restate the problem at a different cutoff.

## 11. Open problems

1. Positive partitions: is the unfinished set at cutoff *N* of size *N*·(log log *N*)<sup>*c*</sup>/log *N* or larger? Only the lower bound of SY-10 is known, and the worst-case upper bound on *k*(*p*) (OP-19) is open.
2. Is there a signed regrouping with heights bounded by a power of the block diameter (rather than by *d*) and delay ratio 2? The transducer has heights up to about *d*/2; the sparse states up to odd(*m*)/2.
3. 1/*e*: does any dyadic subset of its terms with maximum 2<sup>*r*</sup> ≥ 32 exist? Is the minimal signed height at *M* = 2<sup>*r*</sup> equal to *r* − 1 (the data 1, 2, 3 at *r* = 2, 3, 4)?
4. For Vacca, find the exact window for all *N* rather than the tabulated range, and decide whether the delay ratio 3 recurs.
5. Does any regrouping's completed-sum structure give information about digits? Track D proves nothing in this direction.

## 12. Reproduction

```text
python -B scripts/phase38_shell_regrouping_sonnet.py
```

Standard library only; exit code 0 on success, about 4 seconds. The final lines are `checks passed: exact=34624, finite=1934` and `All Phase 38 shell-regrouping checks passed.`

No Lean build, LaTeX build or Hail run was needed, since no Lean statement and no manuscript is changed. All claims labeled Paper proof are unverified by any machine, and cross-model review is not independent human peer review.
