# The *b*-adic reflection of Lambert digits: divisibility-chain constants Σ 1/(*b*<sup>*a*<sub>*n*</sub></sup> − 1) have exact word frequencies from *O*(*K* + *L*) correction digits, polylogarithmic digit counts and a sparse limit measure

**Assignment `W1-W2-Wildcard-Sonnet` (Phase 44, Campaign IX, Track W, Protected Wildcard #2, `claude-sonnet-5-5`).** Worktree branched from `research/phase-44-arithmetic-balance` at `d4879e9`. Replay: `python -B scripts/phase44_wildcard_sonnet.py` (exact integers and `Fraction` only; an embedded AST audit rejects float and complex literals, true division, `math` imports and float calls; about 40 s). Revised after the R5 referee report ([`r5-review-sonnet-tracks-sol.md`](r5-review-sonnet-tracks-sol.md)): the discrepancy enclosures are recomputed at *L* = 120, *K* = 105 with outward rounding, the measure construction and the base are specified, and the overlap with GF-297/298 and W1-GHJ Q41 is credited. **Cross-provider AI review is not independent human peer review**, and nothing in this note has had any review. Evidence labels are used strictly: `Paper proof`, `Finite certificate`, `External input`, `Open`. No benchmark status changes, no roster entry is touched, no registry entry or Lean file is modified (the two deliverable files are the only changes).

## Headline

A *chain* is an integer sequence 2 ≤ *a*<sub>1</sub> | *a*<sub>2</sub> | ⋯ with *m*<sub>*n*</sub> = *a*<sub>*n*+1</sub>/*a*<sub>*n*</sub> ≥ 2. For a base *b* ≥ 2 put

```math
R=\sum_{n\ge1}\frac1{b^{a_n}-1}=\sum_{u\ge1}\nu(u)\,b^{-u},\qquad \nu(u)=\#\{n:a_n\mid u\}.
```

The Phase 43 case is *a*<sub>*n*</sub> = *c*<sup>*n*</sup> (GF-297, GF-298); the same objects include *a*<sub>*n*</sub> = (*n* + 1)!, 2·3<sup>*n*−1</sup>, primorials and every other divisibility chain. Let *w*<sub>*k*</sub> = ⌊*b*<sup>*a*<sub>*k*</sub></sup>*R*⌋ be the integer spelled by the first *a*<sub>*k*</sub> digits.

1. **Reflection identity and *b*-adic duality (Theorem 2, Paper proof).** For every chain and every base, exactly,
   ```math
   w_k \;=\; k+\sum_{i=1}^{a_k-1}\nu(i)\,b^{\,i}.
   ```
   The integer spelled by the first *a*<sub>*k*</sub> digits of *R* is the *reversed* ruler column sequence plus the level counter *k*. Consequently the *b*-adic integer *u*<sub>∞</sub> = lim (*w*<sub>*k*</sub> − *k*) that controls the carry structure in Phase 43 equals Σ<sub>*i*≥1</sub> ν(*i*)*b*<sup>*i*</sup> = Σ<sub>*n*</sub> *b*<sup>*a*<sub>*n*</sub></sup>/(1 − *b*<sup>*a*<sub>*n*</sub></sup>) in ℤ<sub>*b*</sub>: **the Lambert series that defines *R* at the point 1/*b* governs its digits through its own value at the dual point *b*.** (For (2, 2) this reproduces the Phase 43 observations *u*<sub>∞</sub> ≡ 100 mod 256 and *t*<sub>*k*</sub> = ν<sub>2</sub>(*k* + 101).)
2. **Exact word frequencies from *O*(*K* + *L*) correction digits (Theorem 4, Paper proof; Finite certificate).** For every word *v* of length *L* the limiting frequency *p*(*v*) equals an explicit series whose *j*-th term is read off the last *t*<sub>*j*</sub> + *L* digits of *w*<sub>*j*</sub> (a *b*-adic residue of *j* + *u*<sub>∞</sub>) and the first *L* − 1 digits of *R*; the ℓ¹ tail after *K* terms is at most 2(*K* + *L* + 1)/2<sup>*K*</sup>. The *O*(*K* + *L*) count refers to the residue and head digits of the corrections only; the seed at level *j*<sub>0</sub> and integer bit lengths are separate costs (see the Cost paragraph of §4). This replaces the Phase 43 procedure that scans prefixes of length 2<sup>*K*</sup>. All seven Phase 43 certified digit-frequency tables are reproduced to 10<sup>−17</sup>, and word-frequency vectors for words of length 100 are computed.
3. **Polylogarithmic digit counts (Theorem 5, Paper proof; Finite certificate on 933,888 triples).** For *every* chain, base and word of length *L*,
   ```math
   \bigl|\,\mathrm{occ}_v(\text{first }N\text{ digits})-p(v)\,N\,\bigr|\;\le\;a_{j_0}+L\sum_{i=j_0}^{K(N)}(3i+7)\;=\;O_L(\log^2 N),
   ```
   where *K*(*N*) = max{*i* : *a*<sub>*i*</sub> ≤ *N*} ≤ log<sub>2</sub> *N* and *j*<sub>0</sub> is the first level with *a*<sub>*j*</sub> ≥ *L* + *j* + 1. This strengthens the rate *O*<sub>*L*</sub>(log *N*/√*N*) stated in GF-297(4) to *O*<sub>*L*</sub>(log²*N*/*N*) in frequency. At (2, 2) the exact one-count remainder is at most 3.4771 for all *N* ≤ 2<sup>16</sup>.
4. **The limit measure is sparse (Corollaries 6–9, Paper proof).** The first *a*<sub>*K*+1</sub> digits contain at most *s*<sub>0</sub> + (*K* + 1)(*K* + *L*) distinct words of length *L*, although there are *b*<sup>*L*</sup> words. Consequences: (i) a rigorous doubly-exponential-in-*L* lower bound for the waiting time to see every *L*-word, valid for every chain (*T*<sub>*L*</sub> = +∞ is allowed in the definition; finiteness comes from the counter law; the upper bound is GF-298; at (2, 2) all 5-words are *not* yet present at 2<sup>21</sup> digits: exactly 31 of 32); (ii) **for every base *b* and every chain, *R*<sub>*b*,(*a*)</sub> is not normal in its defining base *b*** (the proof says nothing about the value of the same real number in an unrelated radix), elementary and with an explicit chain-uniform cap (*R* is not *L*-normal in base *b* for *L* ≥ 10 when *b* = 2, for *L* ≥ 6 when *b* = 3, for *L* ≥ 5 when *b* = 4 and for *L* ≥ 3 when *b* = 10, for **all** chains); (iii) the limit measure is carried by a full-measure Borel set of Hausdorff dimension 0 (compatible with its full topological support, GF-298).
5. **The limiting extreme discrepancy to 27 digits (Finite certificate).** Because the limit measure is sparse at every depth, the supremum defining *D*<sub>∞</sub> reduces to a few thousand cylinder endpoints. With *L* = 120 and *K* = 105, rounded **outward** (floor of the lower end, ceiling of the upper end, as scaled integers),
   ```math
   D_\infty(R_{2,2};2)\in[0.211806683357029269532497753,\;0.211806683357029269532497755],
   ```
   inside the GF-298 interval (0.211787, 0.211826) and inside the W1-GHJ Q41 interval [0.211806683357029269532497, 0.211806683357029269532498], about 22 orders of magnitude narrower than the former; enclosures for (3, 2), (2, 3), (4, 2) and (10, 2) are in §7. They agree digit for digit with an independent rational evaluation by the R5 referee (the script asserts this agreement). An earlier version of this note printed *truncated* upper endpoints at *K* = 80, which excluded the true value for (3, 2), (4, 2) and (10, 2); that was a rounding error in the display, not in the exact arithmetic. **Observation (finite measurement, `Open`):** the minimum of *H*(*x*) = ν[0, *x*) − *x* is attained at *x* = *R* itself (agreement to 120 binary digits), an Extremal-Endpoint-type self-reference as in GF-279.
6. **Surprise and falsified expectations.** I expected (a) the counting error to be of order √*N*, as for any normal-like sequence, and I expected (b) the frequency series to need prefixes of length 2<sup>*K*</sup>. Both are false: the error is polylogarithmic and the series needs *O*(*K*) *b*-adic digits. I also expected (c) a closed form for *p*<sub>1</sub>(2, 2); that was not found (the *b*-adic shift *u*<sub>∞</sub> has no rational reconstruction with numerator and denominator below 2<sup>1000</sup>; a finite range of candidate shifts only, no conclusion about a general closed form). Only *O*(log² *N*) of the 2<sup>*L*</sup> binary words of length *L* occur in the first *N* digits, which is a much stronger sparsity than the zero finite-state dimension recorded in GF-298.

## §W3 opportunity-selection record

1. **Mathematical observation.** Exploratory runs (scratch code, not replayed by the verifier) counted ones in millions of exact binary digits of Σ 1/(2<sup>2<sup>*n*</sup></sup> − 1) and found a remainder |ones(*N*) − *p*<sub>1</sub>*N*| of only a few units for every tested *N*, not of order √*N* (the verifier replays this for all *N* ≤ 2<sup>16</sup>: maximum 3.4771…, a displayed truncation certified against the tail enclosure, with unique maximiser *N* = 29045). Separately, comparing the exact 2-adic residues of the prefix integers *w*<sub>*k*</sub> with Σ ν(*i*)2<sup>*i*</sup> exposed the reflection identity, with discrepancy exactly the counter *k*. Then the *H*(*x*) = ν[0, *x*) − *x* computation showed its minimum sitting at *x* = *R*.
2. **Connection to repository tools.** GF-297/GF-298 (prefix recursion, counter law, atomless ergodic limit measure, *D*<sub>∞</sub> bounds); GF-279 (Extremal-Endpoint principle and self-referential discrepancy); GF-254/GF-255/GF-289 (exact finite procedures for word frequencies of *q*-series); the arithmetic engine adapter `increment_doubling` in `scripts/arithmetic_engine/discovery.py` (prefix scan, 12,000-digit budget).
3. **Known prior work (provisional; no human literature review has been done).** See §9.
4. **Exact target theorems.** Theorems 1–5 and Corollaries 6–9 below.
5. **Weakest useful intermediate result.** Theorem 2 alone (an integer identity) already makes the carry structure of every chain constant a function of one *b*-adic integer.
6. **Counterexamples and falsifications tested.** §8. In particular a first version of the level-*j*<sub>0</sub> support bound (3 *a*<sub>*j*₀−1</sub>) was false by one word at the (*n* + 1)! chain with *L* = 13 and was repaired to 2 *a*<sub>*j*₀−1</sub> + *L* − 1 before this note was written.
7. **Escalation / manuscript potential.** A short paper "Reflection and polylogarithmic counts for divisibility-chain Lambert numbers" with a Lean-friendly core (§11).

## 1. Setup and notation

A *chain* is (*a*<sub>*n*</sub>)<sub>*n*≥1</sub> with 2 ≤ *a*<sub>1</sub>, *a*<sub>*n*</sub> | *a*<sub>*n*+1</sub> and *m*<sub>*n*</sub> = *a*<sub>*n*+1</sub>/*a*<sub>*n*</sub> ≥ 2, so *a*<sub>*n*</sub> ≥ 2<sup>*n*</sup>. Fix *b* ≥ 2. Put *B*<sub>*k*</sub> = *b*<sup>*a*<sub>*k*</sub></sup>, Φ<sub>*k*</sub> = 1 + *B*<sub>*k*</sub> + ⋯ + *B*<sub>*k*</sub><sup>*m*<sub>*k*</sub>−1</sup> = (*B*<sub>*k*</sub><sup>*m*<sub>*k*</sub></sup> − 1)/(*B*<sub>*k*</sub> − 1), and define integers by *w*<sub>1</sub> = 1, *w*<sub>*k*+1</sub> = Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1. Since 1/(*b*<sup>*a*</sup> − 1) = Σ<sub>*s*≥1</sub> *b*<sup>−*as*</sup>, the series *R* equals Σ<sub>*u*≥1</sub> ν(*u*)*b*<sup>−*u*</sup>. Because consecutive terms of *R* decrease by at least a factor 2 (the ratio (*B* − 1)/(*B*′ − 1) with *B*′ ≥ *B*² is at most 1/(*B* + 1) ≤ 1/3), *R* ≤ *R*<sub>2,2</sub> < 0.4040 for *b* = 2 and *R* ≤ 2/(*b*² − 1) ≤ 1/4 for *b* ≥ 3.

For an integer 0 ≤ *w* < *B*<sub>*k*</sub> write it as a string of exactly *a*<sub>*k*</sub> base-*b* digits; *D*<sub>*k*</sub> is this string for *w*<sub>*k*</sub>. For *w*<sub>*k*</sub>, *t*<sub>*k*</sub> is the length of the trailing run of the digit *b* − 1 and ρ(*s*) the longest run of *b* − 1 in a string *s*. For a word *v* of length *L*: occ<sub>*v*</sub>(*s*) counts positions *i* with *s*<sub>*i*</sub> ⋯ *s*<sub>*i*+*L*−1</sub> = *v* in a string *s*; cocc<sub>*v*</sub>(*s*) counts the same over the *cyclic* string (indices mod |*s*|, |*s*| ≥ *L*); prefix<sub>*r*</sub> is the string of the first *r* digits of *R*.

*Level threshold.* For a fixed *L* let *j*<sub>0</sub> = *j*<sub>0</sub>(*L*) be the least *j* with *a*<sub>*j*</sub> ≥ *L* + *j* + 1. Then *a*<sub>*j*</sub> ≥ *L* + *j* + 1 for all *j* ≥ *j*<sub>0</sub>, because *a*<sub>*j*+1</sub> ≥ 2*a*<sub>*j*</sub> ≥ *L* + *j* + 2. By minimality, *a*<sub>*j*₀−1</sub> < *L* + *j*<sub>0</sub> when *j*<sub>0</sub> ≥ 2.

## 2. The prefix law and the reflection identity

**Theorem 1 (Paper proof; Finite certificate on 232 chain levels of 10 chains).** For every chain and every *b* ≥ 2 and every *k* ≥ 1, ⌊*B*<sub>*k*</sub>*R*⌋ = *w*<sub>*k*</sub>. Moreover *w*<sub>*k*</sub> + 1 < *B*<sub>*k*</sub>, so the first *a*<sub>*k*+1</sub> digits of *R* are *D*<sub>*k*</sub> repeated *m*<sub>*k*</sub> − 1 times followed by the incremented string *w*<sub>*k*</sub> + 1:

```math
D_{k+1}=D_k^{\,m_k-1}\,(D_k+1).
```

*Proof.* Let *P*<sub>*k*</sub> = Σ<sub>*n*<*k*</sub> 1/(*b*<sup>*a*<sub>*n*</sub></sup> − 1) and *Q*<sub>*k*</sub> = Σ<sub>*n*≥*k*</sub> 1/(*b*<sup>*a*<sub>*n*</sub></sup> − 1). For *n* ≤ *k*, *b*<sup>*a*<sub>*n*</sub></sup> − 1 divides *B*<sub>*k*</sub> − 1, so *a*′<sub>*k*</sub> = (*B*<sub>*k*</sub> − 1)*P*<sub>*k*</sub> is an integer. Expanding each term in powers of *B*<sub>*k*</sub><sup>−1</sup>, *Q*<sub>*k*</sub> = Σ<sub>*m*≥1</sub> γ<sub>*k*</sub>(*m*)*B*<sub>*k*</sub><sup>−*m*</sup> with γ<sub>*k*</sub>(*m*) = #{*n* ≥ *k* : *a*<sub>*n*</sub>/*a*<sub>*k*</sub> | *m*}. Here γ<sub>*k*</sub>(1) = 1 (*m*<sub>*k*</sub> ≥ 2) and γ<sub>*k*</sub>(*m*) ≤ 1 + log<sub>2</sub> *m* ≤ *m* (since *a*<sub>*n*</sub>/*a*<sub>*k*</sub> ≥ 2<sup>*n*−*k*</sup>). With *B*<sub>*k*</sub>*P*<sub>*k*</sub> = *a*′<sub>*k*</sub> + *P*<sub>*k*</sub>,

```math
B_kR=a'_k+1+\bigl(P_k+E_k\bigr),\qquad E_k=\sum_{m\ge2}\gamma_k(m)B_k^{1-m}\le\sum_{j\ge1}(j+1)B_k^{-j}=\frac{2B_k-1}{(B_k-1)^2}.
```

For *k* = 1, *P*<sub>1</sub> = 0 and *B*<sub>1</sub> = *b*<sup>*a*<sub>1</sub></sup> ≥ 4 give *E*<sub>1</sub> ≤ 7/9 < 1. For *k* ≥ 2, *B*<sub>*k*</sub> ≥ 2<sup>4</sup> = 16 gives *E*<sub>*k*</sub> ≤ 31/225 and *P*<sub>*k*</sub> ≤ *R* < 0.41, so 0 ≤ *P*<sub>*k*</sub> + *E*<sub>*k*</sub> < 0.55. Hence ⌊*B*<sub>*k*</sub>*R*⌋ = *a*′<sub>*k*</sub> + 1 =: *w*<sub>*k*</sub>. Using *P*<sub>*k*+1</sub> = *P*<sub>*k*</sub> + 1/(*B*<sub>*k*</sub> − 1) and *B*<sub>*k*+1</sub> = *B*<sub>*k*</sub><sup>*m*<sub>*k*</sub></sup>,

```math
a'_{k+1}=(B_k^{m_k}-1)P_k+\frac{B_k^{m_k}-1}{B_k-1}=\Phi_k\bigl((B_k-1)P_k+1\bigr)=\Phi_k(a'_k+1),
```

so *w*<sub>*k*+1</sub> = Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1; also *w*<sub>1</sub> = *a*′<sub>1</sub> + 1 = 1. Finally *w*<sub>*k*</sub> ≤ *B*<sub>*k*</sub>*R* < 0.41 *B*<sub>*k*</sub> and *B*<sub>*k*</sub> ≥ 4 give *w*<sub>*k*</sub> + 1 < *B*<sub>*k*</sub> (for *k* = 1: 2 < 4), and Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1 = *w*<sub>*k*</sub>(*B*<sub>*k*</sub><sup>*m*−1</sup> + ⋯ + *B*<sub>*k*</sub>) + (*w*<sub>*k*</sub> + 1) is the stated concatenation of *a*<sub>*k*</sub>-digit blocks. ∎

The script certifies ⌊*B*<sub>*k*</sub>*R*⌋ = *w*<sub>*k*</sub> by exact enclosures [*S*<sub>*k*+1</sub>, *S*<sub>*k*+1</sub> + 2/(*B*<sub>*k*+2</sub> − 1)] on ten chains (including (*n* + 1)! and the multiplier sequence 3, 4, 2, 3, 4, …) and checks the digit concatenation directly.

**Theorem 2 (reflection identity; Paper proof; Finite certificate).** For every chain, every *b* ≥ 2 and every *k* ≥ 1,

```math
w_k=k+\sum_{i=1}^{a_k-1}\nu(i)\,b^{\,i}\qquad\text{(an identity of integers).}
```

*Proof.* By Theorem 1, *w*<sub>*k*</sub> = 1 + (*B*<sub>*k*</sub> − 1)Σ<sub>*n*<*k*</sub> 1/(*b*<sup>*a*<sub>*n*</sub></sup> − 1). Since *a*<sub>*n*</sub> | *a*<sub>*k*</sub> for *n* < *k*, (*B*<sub>*k*</sub> − 1)/(*b*<sup>*a*<sub>*n*</sub></sup> − 1) = Σ<sub>*s*=0</sub><sup>*a*<sub>*k*</sub>/*a*<sub>*n*</sub>−1</sup> *b*<sup>*a*<sub>*n*</sub>*s*</sup>, hence

```math
w_k=1+\sum_{i=0}^{a_k-1}\#\{n<k:\ a_n\mid i\}\;b^{\,i}.
```

For *i* = 0 the count is *k* − 1. For 1 ≤ *i* < *a*<sub>*k*</sub> no *n* ≥ *k* has *a*<sub>*n*</sub> | *i* (as *a*<sub>*n*</sub> ≥ *a*<sub>*k*</sub> > *i*), so the count is ν(*i*). ∎

**Corollary 2′ (*b*-adic Lambert duality).** The integers *w*<sub>*k*</sub> − *k* converge in ℤ<sub>*b*</sub> = lim← ℤ/*b*<sup>*n*</sup> to

```math
u_\infty=\sum_{i\ge1}\nu(i)\,b^{\,i}=\sum_{n\ge1}\frac{b^{a_n}}{1-b^{a_n}},
```

the Lambert series Σ *x*<sup>*a*<sub>*n*</sub></sup>/(1 − *x*<sup>*a*<sub>*n*</sub></sup>) evaluated *b*-adically at *x* = *b* (the terms tend to 0 since *b*<sup>*a*<sub>*n*</sub></sup> → 0 *b*-adically), while *R* is the same series at *x* = 1/*b* in ℝ. For (*b*, *a*<sub>*n*</sub>) = (2, 2<sup>*n*</sup>), *u*<sub>∞</sub> mod 256 = 4 + 2·16 + 64 = 100, the Phase 43 value, and the script reproduces *t*<sub>*k*</sub> = ν<sub>2</sub>(*k* + 101) for 3 ≤ *k* < 155. Phase 43 gave *u*<sub>∞</sub> = Σ (Φ<sub>*k*</sub> − 1)*w*<sub>*k*</sub>, a non-closed form; Theorem 2 identifies it with a Lambert value.

## 3. The counter law and the run bound

**Theorem 3 (Paper proof; Finite certificate).**

* (a) *w*<sub>*k*</sub> ≡ *w*<sub>*k*₀</sub> + (*k* − *k*₀) (mod *B*<sub>*k*₀</sub>) for 1 ≤ *k*₀ ≤ *k*.
* (b) For *k* ≥ 2, and for *k* = 1 unless (*b*, *a*<sub>1</sub>) = (2, 2), the strings *D*<sub>*k*</sub> and *D*<sub>*k*</sub> + 1 begin with the digit 0.
* (c) ρ(*D*<sub>*k*</sub>) ≤ *k*; in particular *t*<sub>*k*</sub> ≤ *k*.
* (d) *t*<sub>*k*</sub> = max{*t* : *b*<sup>*t*</sup> divides *k* + 1 + *U*<sub>*k*</sub>}, where *U*<sub>*k*</sub> = Σ<sub>1≤*i*<*a*<sub>*k*</sub></sub> ν(*i*)*b*<sup>*i*</sup>. The last *n* ≤ *a*<sub>*k*</sub> digits of *D*<sub>*k*</sub> spell (*k* + *U*<sub>*k*</sub>) mod *b*<sup>*n*</sup>, and *D*<sub>*k*</sub> + 1 ends with the digits of (*k* + 1 + *U*<sub>*k*</sub>) mod *b*<sup>*n*</sup> (*n* ≤ *a*<sub>*k*</sub>, *n* > *t*<sub>*k*</sub>).

*Proof.* (a) *w*<sub>*j*+1</sub> − *w*<sub>*j*</sub> − 1 = (Φ<sub>*j*</sub> − 1)*w*<sub>*j*</sub> is divisible by *B*<sub>*j*</sub> and *B*<sub>*k*₀</sub> | *B*<sub>*j*</sub> for *j* ≥ *k*₀; sum over *j* = *k*₀, …, *k* − 1.

(b) For *k* ≥ 2: *B*<sub>*k*</sub> ≥ 16. If *b* = 2, *R* + 1/*B*<sub>*k*</sub> < 0.4040 + 0.0625 < 1/2. If *b* ≥ 3, 2*b*/(*b*² − 1) ≤ 3/4 (equivalent to 3*b*² − 8*b* − 3 ≥ 0, true for *b* ≥ 3), so *R* ≤ 2/(*b*² − 1) ≤ 3/(4*b*), and 1/*B*<sub>*k*</sub> ≤ *b*<sup>−4</sup> < 1/(4*b*); so *R* + 1/*B*<sub>*k*</sub> < 1/*b*. Then *w*<sub>*k*</sub> + 1 ≤ *B*<sub>*k*</sub>*R* + 1 < *B*<sub>*k*</sub>(*R* + 1/*B*<sub>*k*</sub>) < *B*<sub>*k*</sub>/*b*, which says both *a*<sub>*k*</sub>-digit strings begin with 0. For *k* = 1: *w*<sub>1</sub> + 1 = 2 < *B*<sub>1</sub>/*b* = *b*<sup>*a*<sub>1</sub>−1</sup> unless *b*<sup>*a*<sub>1</sub>−1</sup> = 2, that is (*b*, *a*<sub>1</sub>) = (2, 2).

(c) *Increment step.* Adding 1 turns the trailing run of (*b* − 1)s into 0s and replaces the digit *e* < *b* − 1 above it by *e* + 1; this can create or extend at most one run of (*b* − 1)s, by at most one digit. So ρ(*w* + 1) ≤ ρ(*w*) + 1. *Induction.* By Theorem 1, *D*<sub>*k*+1</sub> = *D*<sub>*k*</sub><sup>*m*−1</sup>(*D*<sub>*k*</sub> + 1). When both blocks begin with 0 (part (b)), no run crosses a block boundary, so ρ(*D*<sub>*k*+1</sub>) = max(ρ(*D*<sub>*k*</sub>), ρ(*D*<sub>*k*</sub> + 1)) ≤ ρ(*D*<sub>*k*</sub>) + 1. Base: *D*<sub>1</sub> = 0⋯01, ρ ≤ 1. In the exceptional case (2, 2), *D*<sub>2</sub> = (01)<sup>*m*<sub>1</sub>−1</sup>10 has ρ = 2, and the induction starts at *k* = 2.

(d) By (c) and the leading 0, *D*<sub>*k*</sub> is not all (*b* − 1)s and *w*<sub>*k*</sub> + 1 < *B*<sub>*k*</sub>; the digit above the trailing run is *e* < *b* − 1, so *w*<sub>*k*</sub> + 1 ends in exactly *t*<sub>*k*</sub> zero digits followed by the nonzero digit *e* + 1, i.e. *t*<sub>*k*</sub> = max{*t* : *b*<sup>*t*</sup> | *w*<sub>*k*</sub> + 1}. By Theorem 2, *w*<sub>*k*</sub> + 1 ≡ *k* + 1 + *U*<sub>*k*</sub> (mod *b*<sup>*n*</sup>) for every *n* ≤ *a*<sub>*k*</sub>, since *b*<sup>*i*</sup> ≡ 0 for *i* ≥ *n*. As *t*<sub>*k*</sub> < *a*<sub>*k*</sub>, the congruence mod *B*<sub>*k*</sub> determines *t*<sub>*k*</sub>; the digit statements are the same congruence read digitwise. ∎

The script checks (a) for all 1 ≤ *k*<sub>0</sub> ≤ *k* ≤ 6 on ten chains, compares *t*<sub>*k*</sub> computed from the digit string with *t*<sub>*k*</sub> computed from (d), and checks ρ(*D*<sub>*k*</sub>) ≤ *k* on every level whose string has at most 6000 digits.

## 4. The local recursion and exact word frequencies

Fix a word *v* of length *L* and *j* ≥ *j*<sub>0</sub> = *j*<sub>0</sub>(*L*). The *cyclic word* of *D*<sub>*j*+1</sub> has length *a*<sub>*j*+1</sub> = *m*<sub>*j*</sub>*a*<sub>*j*</sub> and *L* ≤ *a*<sub>*j*</sub>.

**Lemma A (cyclic step; Paper proof; Finite certificate on 269 (chain, *L*, level) triples).** Let *H* be the first *L* − 1 digits of *R*. Let *x* be the last *t*<sub>*j*</sub> + *L* digits of *D*<sub>*j*</sub> and *x*′ the last *t*<sub>*j*</sub> + *L* digits of *D*<sub>*j*</sub> + 1 (Theorem 3(d)). Let *N*<sub>old</sub>(*v*), *N*<sub>new</sub>(*v*) be the numbers of windows of length *L* equal to *v* in the strings *xH* and *x*′*H* (each has exactly *t*<sub>*j*</sub> + *L* windows). Then

```math
\mathrm{cocc}_v(D_{j+1})=m_j\,\mathrm{cocc}_v(D_j)+\Delta_v(j),\qquad \Delta_v(j)=N_{\rm new}(v)-N_{\rm old}(v),\qquad \sum_v|\Delta_v(j)|\le2(t_j+L).
```

*Proof.* The cyclic word [*D*<sub>*j*</sub>]<sup>*m*</sup> of length *m*<sub>*j*</sub>*a*<sub>*j*</sub> has cocc<sub>*v*</sub> = *m*<sub>*j*</sub> cocc<sub>*v*</sub>(*D*<sub>*j*</sub>), because each window sees the same cyclic neighbours as in the cyclic word *D*<sub>*j*</sub> (as *L* ≤ *a*<sub>*j*</sub>). By Theorem 1, the cyclic word of *D*<sub>*j*+1</sub> differs from it in exactly the last *t*<sub>*j*</sub> + 1 positions (the trailing (*b* − 1)s become 0, the digit *e* becomes *e* + 1). A window differs only if it contains one of these *t*<sub>*j*</sub> + 1 consecutive positions: its start lies in a range of (*t*<sub>*j*</sub> + 1) + (*L* − 1) = *t*<sub>*j*</sub> + *L* consecutive starts. These windows read the last *t*<sub>*j*</sub> + *L* digits of the last block followed, cyclically, by the first *L* − 1 digits of the first block, which is *H* (the first block is *D*<sub>*j*</sub>, a prefix of *R*). Each differing window removes one word and adds one, whence the bound on Σ<sub>*v*</sub>|Δ<sub>*v*</sub>|. ∎

**Theorem 4 (exact word frequencies; Paper proof; Finite certificate).** For every chain, base *b* and word *v* of length *L* the following hold.

* (a) The limit *p*(*v*) = lim<sub>*K*→∞</sub> cocc<sub>*v*</sub>(*D*<sub>*K*</sub>)/*a*<sub>*K*</sub> exists and
  ```math
  p(v)=\frac{\mathrm{cocc}_v(D_{j_0})}{a_{j_0}}+\sum_{j\ge j_0}\frac{\Delta_v(j)}{a_{j+1}} ,\qquad |\Delta_v(j)|\le t_j+L\le L(j+1).
  ```
* (b) With *f*<sub>*K*</sub>(*v*) = cocc<sub>*v*</sub>(*D*<sub>*K*</sub>)/*a*<sub>*K*</sub> one has Σ<sub>*v*</sub> *f*<sub>*K*</sub>(*v*) = 1, |*p*(*v*) − *f*<sub>*K*</sub>(*v*)| ≤ Σ<sub>*j*≥*K*</sub> (*t*<sub>*j*</sub> + *L*)/*a*<sub>*j*+1</sub>, and
  ```math
  \sum_v\bigl|p(v)-f_K(v)\bigr|\;\le\;\tau_K(L):=\frac{2(K+L+1)}{2^{K}} .
  ```
  This is an ℓ¹ bound; under the probability convention *d*<sub>TV</sub> = ½‖·‖₁ the total-variation bound is half of it. It is independent of *b* and can improve with the actual *a*<sub>*j*+1</sub>.
* (c) *Reading the data.* Every Δ<sub>*v*</sub>(*j*) is computed from *H* (*L* − 1 digits of *R*) and the *b*-adic residue (*j* + *U*<sub>*j*</sub>) mod *b*<sup>*t*<sub>*j*</sub>+*L*</sup>, i.e. from *O*(*j* + *L*) digits of *u*<sub>∞</sub>. No string of length *a*<sub>*j*</sub> is built beyond level *j*<sub>0</sub>.

*Proof.* (a) Lemma A gives *f*<sub>*j*+1</sub>(*v*) − *f*<sub>*j*</sub>(*v*) = Δ<sub>*v*</sub>(*j*)/*a*<sub>*j*+1</sub>, and |Δ<sub>*v*</sub>(*j*)| ≤ *t*<sub>*j*</sub> + *L* ≤ *j* + *L* ≤ *L*(*j* + 1) by Theorem 3(c). Since *a*<sub>*j*+1</sub> ≥ 2<sup>*j*+1</sup>, the series converges absolutely. (b) Telescoping gives the first inequality; summing Lemma A over *v* gives Σ<sub>*v*</sub>|*p* − *f*<sub>*K*</sub>| ≤ Σ<sub>*j*≥*K*</sub> 2(*j* + *L*)/2<sup>*j*+1</sup> = 2(*K* + *L* + 1)/2<sup>*K*</sup> (using Σ<sub>*s*≥0</sub>(*K* + *L* + *s*)2<sup>−*s*−1</sup> = *K* + *L* + 1). Σ<sub>*v*</sub> *f*<sub>*K*</sub> = 1 because the cyclic word has *a*<sub>*K*</sub> windows. (c) is Theorem 3(d) and Lemma A. ∎

**Decision procedure (spec for the arithmetic engine).** Input: base *b*, a chain given by a rule *k* ↦ *m*<sub>*k*</sub>, a word length *L*, a depth *K*, and a mode.

1. Compute *j*<sub>0</sub>(*L*); compute *D*<sub>*j*₀</sub> from *w*<sub>1</sub> = 1, *w*<sub>*k*+1</sub> = Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1; set *H* to its first *L* − 1 digits; compute the seed table *C*<sub>*j*₀</sub> = cyclic *L*-window counts of *D*<sub>*j*₀</sub>.
2. For *j* = *j*<sub>0</sub>, …, *K* − 1: compute *t*<sub>*j*</sub> and the last *t*<sub>*j*</sub> + *L* digits of *D*<sub>*j*</sub> from (*j* + *U*<sub>*j*</sub>) mod *b*<sup>*t*<sub>*j*</sub>+*L*</sup>, append *H*, form the old and new local strings and the sparse correction Δ(*j*).
3. Output *C*<sub>*K*</sub> = (*a*<sub>*K*</sub>/*a*<sub>*j*₀</sub>) *C*<sub>*j*₀</sub> + Σ<sub>*j*=*j*₀</sub><sup>*K*−1</sup> (*a*<sub>*K*</sub>/*a*<sub>*j*+1</sub>) Δ(*j*), where *a*<sub>*K*</sub>/*a*<sub>*j*+1</sub> = *m*<sub>*j*+1</sub> ⋯ *m*<sub>*K*−1</sub> is an integer; the table is scaled once, not at every level (the level-by-level recursion *C*<sub>*j*+1</sub> = *m*<sub>*j*</sub>*C*<sub>*j*</sub> + Δ(*j*) is equivalent and is kept as a cross-check). Then *f*<sub>*K*</sub>(*v*) = *C*<sub>*K*</sub>(*v*)/*a*<sub>*K*</sub> for every word *v*, with certified ℓ¹ tail τ<sub>*K*</sub>(*L*); optional modes: support size (Corollary 6), cylinder CDF and discrepancy enclosure (§7), universal nonnormality threshold (Corollary 8).

*Cost.* The *correction data* (the residues (*j* + *U*<sub>*j*</sub>) mod *b*<sup>*t*<sub>*j*</sub>+*L*</sup> and the head *H*) need *O*(*K* + *L*) base-*b* digits of *u*<sub>∞</sub> and of *R*, and each level touches at most *t*<sub>*j*</sub> + *L* ≤ *j* + *L* windows. That statement is **not** a bound on the whole computation: building the seed *D*<sub>*j*₀</sub> costs *O*(*a*<sub>*j*₀</sub>) digit operations, which can jump arbitrarily with the first multipliers (polynomial in *L* only for bounded multipliers such as *a*<sub>*n*</sub> = *c*<sup>*n*</sup>), the weights *a*<sub>*K*</sub>/*a*<sub>*j*+1</sub> and the counts are integers with up to log<sub>2</sub> *a*<sub>*K*</sub> bits, and the cyclic-level cross-check recursion copies and multiplies the whole accumulated table at every level. The prefix-scan adapter `increment_doubling` needs a string of length *c*<sup>*k*</sup> to reach accuracy about *k*·*c*<sup>−*k*</sup>; the correction data reach 2(*K* + *L* + 1)/2<sup>*K*</sup> from *O*(*K* + *L*) digits.

The script runs this procedure at *K* = 70 for *L* = 1 and reproduces all seven Phase 43 digit-frequency tables (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2), (10, 2) to 10<sup>−17</sup>, and the Phase 43 series *p*<sub>1</sub> = 1 − ½ Σ *t*<sub>*k*</sub>2<sup>−*k*</sup> from the residues of *u*<sub>∞</sub>. It also checks the recursion against brute-force cyclic counts of the actual strings *D*<sub>*j*</sub> for *L* = 1, …, 4 on all levels with *a*<sub>*j*</sub> ≤ 3000 and on seven chains, and that the counts for *L* and *L* + 1 are exactly marginal-consistent. Selected values:

| chain, base | digit frequencies *p*<sub>0</sub>, *p*<sub>1</sub>, … |
|---|---|
| *a*<sub>*n*</sub> = 2<sup>*n*</sup>, *b* = 2 | 0.462989253565433725, **0.537010746434566274** |
| *a*<sub>*n*</sub> = 3<sup>*n*</sup>, *b* = 2 | 0.637804854821747528, 0.362195145178252471 |
| *a*<sub>*n*</sub> = 2<sup>*n*</sup>, *b* = 3 | 0.448140892745142485, 0.393354023943442065, 0.158505083311415448 |
| *a*<sub>*n*</sub> = (*n* + 1)!, *b* = 2 | *p*<sub>1</sub> = 0.5264112117742901… (new) |
| *a*<sub>1</sub> = 2, *m*<sub>1</sub> = 50, *m*<sub>*k*</sub> = 2, *b* = 2 | *p*<sub>1</sub> = 0.5014706646794106… (new; deviation from ½ is about 0.0735/*m*<sub>1</sub>) |

## 5. Polylogarithmic counts

**Lemma B (Paper proof).** For *i* ≥ *j*<sub>0</sub>, *a*<sub>*i*+1</sub>|*f*<sub>*i*</sub>(*v*) − *p*(*v*)| ≤ *L*(2*i* + 4).

*Proof.* By Theorem 4(a) and *t*<sub>*j*</sub> + *L* ≤ *L*(*j* + 1), |*f*<sub>*i*</sub> − *p*| ≤ *L* Σ<sub>*j*≥*i*</sub> (*j* + 1)/*a*<sub>*j*+1</sub>. Multiplying by *a*<sub>*i*+1</sub> and using *a*<sub>*i*+1</sub>/*a*<sub>*j*+1</sub> ≤ 2<sup>−(*j*−*i*)</sup>, the sum is at most *L* Σ<sub>*s*≥0</sub> (*i* + *s* + 1)2<sup>−*s*</sup> = *L*(2*i* + 4). ∎

**Lemma C (prefix decomposition; Paper proof).** Let *i* ≥ *j*<sub>0</sub> and 0 ≤ *r* < *a*<sub>*i*+1</sub>; write *r* = *n a*<sub>*i*</sub> + *r*′ with 0 ≤ *n* < *m*<sub>*i*</sub> and 0 ≤ *r*′ < *a*<sub>*i*</sub>. Then

```math
\bigl|\mathrm{occ}_v(\mathrm{prefix}_r)-n\,\mathrm{cocc}_v(D_i)-\mathrm{occ}_v(\mathrm{prefix}_{r'})\bigr|\le L(i+3).
```

*Proof.* By Theorem 1, prefix<sub>*r*</sub> is a prefix of *D*<sub>*i*+1</sub> = *D*<sub>*i*</sub><sup>*m*−1</sup>(*D*<sub>*i*</sub> + 1), hence equals *D*<sub>*i*</sub><sup>*n*</sup>·*s*, where *s* is the first *r*′ digits of the (*n* + 1)-st block, which is *D*<sub>*i*</sub> if *n* + 1 < *m*<sub>*i*</sub> and *D*<sub>*i*</sub> + 1 if *n* + 1 = *m*<sub>*i*</sub>. (i) The linear count of *D*<sub>*i*</sub><sup>*n*</sup> equals *n*·cocc<sub>*v*</sub>(*D*<sub>*i*</sub>) minus the number *X* ≤ *L* − 1 of cyclic windows that start in the last *L* − 1 positions. (ii) At most *L* − 1 windows start in *D*<sub>*i*</sub><sup>*n*</sup> and end in *s*. (iii) *s* is the length-*r*′ prefix of *D*<sub>*i*</sub>, which is prefix<sub>*r*′</sub>, except that when the block is *D*<sub>*i*</sub> + 1 the string *s* differs from it in at most the *t*<sub>*i*</sub> + 1 modified positions, which affect at most *t*<sub>*i*</sub> + *L* windows. The total error is at most 2(*L* − 1) + *t*<sub>*i*</sub> + *L* ≤ *L*(*i* + 3) by Theorem 3(c). ∎

**Theorem 5 (polylogarithmic counts; Paper proof; Finite certificate).** Let *N* ≥ 1 and *K* = *K*(*N*) = max{*i* : *a*<sub>*i*</sub> ≤ *N*} (declare *K*(*N*) = 0 when this set is empty). For every chain, every base *b* ≥ 2 and every word *v* of length *L*,

```math
\bigl|\mathrm{occ}_v(\mathrm{prefix}_N)-p(v)\,N\bigr|\;\le\;a_{j_0}+L\sum_{i=j_0}^{K}(3i+7)\;\le\;a_{j_0}+3L\,(\log_2N+3)^2 .
```

(If *K* < *j*<sub>0</sub> the bound *a*<sub>*j*₀</sub> alone holds; for a fixed chain the initial term *a*<sub>*j*₀</sub> = *a*<sub>*j*₀(*L*)</sub> depends on *L*.) In particular *p*(*v*) is the limiting frequency of *v* along *all* *N*, with error *O*<sub>*L*</sub>(log²*N*/*N*).

*Proof.* If *N* < *a*<sub>*j*₀</sub>, both occ<sub>*v*</sub> and *p*(*v*)*N* lie in [0, *N*], so the difference is below *a*<sub>*j*₀</sub>. Otherwise *N* < *a*<sub>*K*+1</sub>. Apply Lemma C at level *K* with *r* = *N*, then at level *K* − 1 with *r* = the remainder, and so on down to level *j*<sub>0</sub>, producing the mixed-radix expansion *N* = Σ<sub>*i*=*j*₀</sub><sup>*K*</sup> *n*<sub>*i*</sub>*a*<sub>*i*</sub> + *r*<sub>0</sub> with 0 ≤ *n*<sub>*i*</sub> < *m*<sub>*i*</sub> and 0 ≤ *r*<sub>0</sub> < *a*<sub>*j*₀</sub>. Summing the errors of Lemma C,

```math
\mathrm{occ}_v(\mathrm{prefix}_N)-pN=\sum_{i=j_0}^{K}n_i\bigl(\mathrm{cocc}_v(D_i)-p\,a_i\bigr)+\bigl[\mathrm{occ}_v(\mathrm{prefix}_{r_0})-p\,r_0\bigr]+\theta,\qquad|\theta|\le\sum_{i=j_0}^{K}L(i+3).
```

Since *n*<sub>*i*</sub>*a*<sub>*i*</sub> < *a*<sub>*i*+1</sub>, Lemma B gives |*n*<sub>*i*</sub>(cocc<sub>*v*</sub>(*D*<sub>*i*</sub>) − *p a*<sub>*i*</sub>)| = *n*<sub>*i*</sub>*a*<sub>*i*</sub>|*f*<sub>*i*</sub> − *p*| ≤ *L*(2*i* + 4); the bracket is below *a*<sub>*j*₀</sub>. Adding, the total is at most *a*<sub>*j*₀</sub> + *L* Σ (2*i* + 4 + *i* + 3) = *a*<sub>*j*₀</sub> + *L* Σ (3*i* + 7). Finally *K* ≤ log<sub>2</sub> *N* because *a*<sub>*K*</sub> ≥ 2<sup>*K*</sup>, and Σ<sub>*i*≤*K*</sub> (3*i* + 7) ≤ (*K* + 1)(3*K* + 7)/… ≤ 3(*K* + 3)<sup>2</sup>. ∎

The script verifies the displayed inequality for the true *p*(*v*) by asserting |occ<sub>*v*</sub> − *f*<sub>70</sub>(*v*)*N*| + τ<sub>70</sub>(*L*)·*N* ≤ the bound (so it holds for every *p*(*v*) in the enclosure) for **every** *N* ≤ 2<sup>13</sup> on ten chains, *L* ∈ {1, 2, 3} and the three most frequent and the rarest present word: 933,888 triples, no failure, with a measured maximal fraction 0.2414 of the allowed deviation used (finite measurement). For (2, 2) the exact one-count remainder satisfies max<sub>*N*≤2<sup>16</sup></sub> |ones(*N*) − *p*<sub>1</sub>*N*| = 3.4771… (a displayed 4-digit truncation, at *N* = 29045; the script certifies the truncation and the uniqueness of the maximiser against the tail enclosure; the theorem bound there is 407). I do not claim that *O*(log² *N*) is sharp; the data are consistent with *O*(log *N*) or even bounded counts for (2, 2), which I leave `Open`.

**Remark 5′ (optional strengthening; Paper proof).** For each *r* ≥ 1 the condition *t*<sub>*i*</sub> ≥ *r* means *b*<sup>*r*</sup> | *i* + 1 + *U*<sub>*i*</sub> (Theorem 3(d)), and *U*<sub>*i*</sub> ≡ *u*<sub>∞</sub> mod *b*<sup>*a*<sub>*i*</sub></sup>, so *i* lies in one residue class modulo *b*<sup>*r*</sup>; also *r* ≤ *t*<sub>*i*</sub> ≤ *i* (Theorem 3(c)). Hence Σ<sub>*i*≤*K*</sub> *t*<sub>*i*</sub> = Σ<sub>*r*≥1</sub> #{*i* ≤ *K* : *t*<sub>*i*</sub> ≥ *r*} ≤ Σ<sub>*r*=1</sub><sup>*K*</sup> (*K*/*b*<sup>*r*</sup> + 1) ≤ 2*K* (the script checks Σ *t*<sub>*i*</sub> ≤ 2*K* and the residue-class structure on all ten chains for *K* ≤ 150). Summing the tail bounds over *i* ≤ *K* before replacing each *t*<sub>*j*</sub> by *j*, the terms *j* ≤ *K* cost at most 2 Σ<sub>*j*≤*K*</sub> (*t*<sub>*j*</sub> + *L*), the remaining terms at most 2 Σ<sub>*s*≥1</sub> (*K* + *s* + *L*) 2<sup>−*s*</sup>, and the Lemma C errors also sum to *O*<sub>*L*</sub>(*K*). So the bound of Theorem 5 improves to *a*<sub>*j*₀</sub> + *O*<sub>*L*</sub>(*K* + 1), in particular *O*<sub>*L*</sub>(log *N*) for a fixed chain, and the support bound of Corollary 6 to *s*<sub>0</sub> + *O*<sub>*L*</sub>(*K*) at fixed *L*. Bounded counting error remains `Open`.

*Scope.* Theorem 5 is a statement about prefixes (windows starting at digit 1). I do not claim the uniform-in-window version, which would give unique ergodicity of the orbit-closure subshift; it needs the block identity of Phase 43 Lemma 2 with its overflow cases for arbitrary multipliers (`Open`).

## 6. The sparse limit measure

**Corollary 6 (support; Paper proof; Finite certificate).** The set 𝒮<sub>*K*</sub>(*L*) of words of length *L* occurring cyclically in *D*<sub>*K*</sub> has |𝒮<sub>*K*</sub>(*L*)| ≤ *s*<sub>0</sub> + Σ<sub>*j*=*j*₀</sub><sup>*K*−1</sup>(*t*<sub>*j*</sub> + *L*) ≤ *s*<sub>0</sub> + (*K* − *j*<sub>0</sub>)(*K* − 1 + *L*), where *s*<sub>0</sub> = *L* + 1 for *j*<sub>0</sub> = 1 (then *D*<sub>1</sub> = 0<sup>*a*<sub>1</sub>−1</sup>1 and *a*<sub>1</sub> ≥ *L* + 2) and *s*<sub>0</sub> = min(*a*<sub>*j*₀</sub>, 2*a*<sub>*j*₀−1</sub> + *L* − 1) ≤ 3*L* + 2*j*<sub>0</sub> − 3 for *j*<sub>0</sub> ≥ 2 (by minimality of *j*<sub>0</sub>, *a*<sub>*j*₀−1</sub> < *L* + *j*<sub>0</sub>).

*Proof.* Windows not touching the modified positions at level *j* occur in *D*<sub>*j*</sub>, so 𝒮<sub>*j*+1</sub> ⊆ 𝒮<sub>*j*</sub> ∪ (the at most *t*<sub>*j*</sub> + *L* words of the new windows), by Lemma A. For the start, |𝒮<sub>*j*₀</sub>| ≤ *a*<sub>*j*₀</sub>; if *j*<sub>0</sub> = 1 the windows of 0<sup>*a*<sub>1</sub>−1</sup>1 are the all-zero word and the *L* words containing the single 1; if *j*<sub>0</sub> ≥ 2, write *a*′ = *a*<sub>*j*₀−1</sub> and *D*<sub>*j*₀</sub> = (*D*′)<sup>*m*−1</sup>(*D*′ + 1): windows that avoid the last block and its *L* − 1 predecessors lie in the periodic part and take at most *a*′ values; the others start in a range of *a*′ + *L* − 1 positions. ∎

At (2, 2), the numbers of distinct cyclic *L*-words in the first 2<sup>24</sup> digits for *L* = 1, …, 6 are 2, 4, 8, 16, 32, 55 against the bounds 47, 71, 92, 113, 134, 154 (script). The bound 2*a*<sub>*j*₀−1</sub> + *L* − 1 is checked at 388 (chain, *L*) pairs, and the seed count *L* + 1 at *j*<sub>0</sub> = 1.

**Corollary 7 (waiting time; Paper proof; Finite certificate).** Let *T*<sub>*L*</sub> be the least *N* such that all *b*<sup>*L*</sup> words of length *L* occur in the first *N* digits, with *T*<sub>*L*</sub> = +∞ if no such *N* exists (it is finite for every chain: the counter law cycles through every residue of *w*<sub>*k*</sub> modulo *b*<sup>*L*</sup> once *a*<sub>*k*</sub> ≥ *L*). Then *T*<sub>*L*</sub> ≥ *b*<sup>*L*</sup> + *L* − 1; and if the seed bound *s*<sub>0</sub> is below *b*<sup>*L*</sup>, then *T*<sub>*L*</sub> ≥ *a*<sub>*K*\*</sub>, where *K*\* is the least *K* with *s*<sub>0</sub> + Σ<sub>*j*=*j*₀</sub><sup>*K*</sup>(*t*<sub>*j*</sub> + *L*) ≥ *b*<sup>*L*</sup>. *Proof.* If *N* < *a*<sub>*K*+1</sub> then the first *N* digits lie in *D*<sub>*K*+1</sub>, whose support has at most the Corollary 6 bound. ∎ Since *s*<sub>0</sub> = *O*(*L* + *j*<sub>0</sub>) and *j*<sub>0</sub> ≤ *L* + 8, one has *K*\* = Ω(*b*<sup>*L*/2</sup>) as *L* → ∞ for every chain, and *a*<sub>*K*</sub> ≥ 2<sup>*K*</sup> gives a doubly exponential lower bound *T*<sub>*L*</sub> ≥ 2<sup>Ω(*b*<sup>*L*/2</sup>)</sup>; for *a*<sub>*n*</sub> = *c*<sup>*n*</sup> this is *c*<sup>Ω(*b*<sup>*L*/2</sup>)</sup>, below the GF-298 upper bound *c*<sup>*s*+*b*<sup>*L*</sup>−1</sup>; the exact exponent is not determined here (`Open`). At (2, 2) the scan gives (*L*, *T*<sub>*L*</sub>, proven lower bound) = (1, 2, 2), (2, 5, 5), (3, 16, 10), (4, 2048, 19); for *L* = 5, *T*<sub>5</sub> > 2<sup>21</sup> because exactly 31 of 32 words occur in the first 2<sup>21</sup> digits (finite measurement).

**Corollary 8 (every divisibility-chain Lambert number is nonnormal in its defining base; Paper proof; Finite certificate for the caps).** Let *L* ≥ 1, *K* = *L* + 8 and *A* = *s*<sub>0</sub> + (*K* − *j*<sub>0</sub>)(*K* + *L* − 1). If *b*<sup>*L*</sup> > 2*A*, then *R* = *R*<sub>*b*,(*a*)</sub> is not *L*-normal in base *b*. Consequently, **for every *b* and every chain, *R*<sub>*b*,(*a*)</sub> is not normal in base *b*.** The proof says nothing about the digits of the same real number in an unrelated radix. Failure of *L*-normality excludes all higher orders by marginalization.

*Proof.* Suppose *p*(*v*) = *b*<sup>−*L*</sup> for all *v*. By Theorem 4(b) with *K* = *L* + 8, Σ<sub>*v*∈𝒮<sub>*K*</sub></sub> *p*(*v*) ≥ 1 − τ<sub>*K*</sub>(*L*) = 1 − 2(2*L* + 9)/2<sup>*L*+8</sup> ≥ 1/2, because *f*<sub>*K*</sub> is supported on 𝒮<sub>*K*</sub> and has total mass 1. But the left side is |𝒮<sub>*K*</sub>|*b*<sup>−*L*</sup> ≤ *A b*<sup>−*L*</sup>, so *b*<sup>*L*</sup> ≤ 2*A*. For the chain-uniform statement note *j*<sub>0</sub> ≤ *L* + 8 (2<sup>*j*₀−1</sup> ≤ *a*<sub>*j*₀−1</sub> < *L* + *j*<sub>0</sub>); for *j*<sub>0</sub> = 1, *s*<sub>0</sub> = *L* + 1 and *A* ≤ *L* + 1 + (*L* + 7)(2*L* + 7) = 2*L*² + 22*L* + 50; for *j*<sub>0</sub> ≥ 2, *s*<sub>0</sub> ≤ 3*L* + 2*j*<sub>0</sub> − 3 and *A* ≤ 3*L* + 2*j*<sub>0</sub> − 3 + (*L* + 8 − *j*<sub>0</sub>)(2*L* + 7), which decreases in *j*<sub>0</sub> and is at most 2*L*² + 22*L* + 43. So *A* ≤ 2*L*² + 22*L* + 50 for **every** chain, while *b*<sup>*L*</sup> grows exponentially. ∎

The script evaluates the chain-by-chain cap, the least *L* with *b*<sup>*L*</sup> > 2*A*, for (*b*, chain): (2, 2<sup>*n*</sup>) 10; (3, 2<sup>*n*</sup>) 6; (2, 3<sup>*n*</sup>) 10; (4, 2<sup>*n*</sup>) 5; (10, 2<sup>*n*</sup>) 3; (2, 50<sup>*n*</sup>) 10; (2, (*n* + 1)!) 10; (2, 50·3<sup>*n*−1</sup>) 10; and verifies on the ten-chain bank that *A* ≤ 2*L*² + 22*L* + 50 for *L* < 70 and that *b*<sup>*L*</sup> > 2(2*L*² + 22*L* + 50) first holds at *L* = 10, 6, 5, 4, 4, 3, 3, 3, 3 for *b* = 2, …, 10 and for all larger *L* up to 400 (the first three values for *b* = 2, 3, 4 and the value 3 for *b* = 10 are the chain-uniform caps quoted above). So *R* has binary normality order at most 9 (and in base 10 at most 2) for every chain. This is weaker than the sharp simple-nonnormality results of GF-298 where those apply, but it is elementary, unconditional, and covers every chain, including the pairs (e.g. base 2 with large *m*<sub>1</sub>) whose digit frequencies are within 10<sup>−4</sup> of uniform.

**Corollary 9 (Hausdorff dimension; Paper proof).** The limit measure ν = ν<sub>*b*,(*a*)</sub> on [0, 1] with ν(*I*<sub>*v*</sub>) = *p*(*v*) is carried by a Borel set of Hausdorff dimension 0.

*Construction of ν.* The prefix frequencies *p*(*v*) are nonnegative, sum to 1 over words of each length (right marginal consistency, Theorem 4) and satisfy left marginal consistency, so they define a shift-invariant probability measure on the full symbolic shift {0, …, *b*−1}<sup>ℕ</sup> (Kolmogorov). The prefix empirical measures converge on symbolic cylinders, hence weakly, and the radix map from the compact full shift to [0, 1] is continuous, so ν is the weak limit of the orbit measures of *R*. To identify the real half-open cylinder masses ν(*I*<sub>*v*</sub>) = *p*(*v*) one only has to exclude the sequences ending in (*b* − 1)<sup>∞</sup>. For *L* large take *K* = ⌊*L*/2⌋ ≥ *j*<sub>0</sub>(*L*): Theorem 3(b, c) rules out the word (*b* − 1)<sup>*L*</sup> in the cyclic *D*<sub>*K*</sub>, so its limiting frequency is at most τ<sub>*K*</sub>(*L*) → 0; hence the symbolic mass of (*b* − 1)<sup>*L*</sup> tends to 0 and invariance eliminates eventual (*b* − 1)<sup>∞</sup> tails. In particular ν has no mass on these representations.

*Proof of dimension 0.* Let *E*<sub>*L*</sub> be the union of the *b*-adic intervals *I*<sub>*v*</sub>, *v* ∈ 𝒮<sub>*L*+8</sub>(*L*): at most *A*<sub>*L*</sub> = *s*<sub>0</sub> + 8(2*L* + 7) + … = *O*(*L*²) intervals of length *b*<sup>−*L*</sup> (chain-uniformly *A*<sub>*L*</sub> ≤ 2*L*² + 22*L* + 50). By Theorem 4(b), ν([0, 1] ∖ *E*<sub>*L*</sub>) ≤ 2(2*L* + 9)/2<sup>*L*+8</sup>, which is summable in *L*. By Borel–Cantelli on an eventual full-mass carrier, ν-almost every point lies in *E*<sub>*L*</sub> for all large *L*, i.e. in *G* = ∪<sub>*L*₀</sub> ∩<sub>*L*≥*L*₀</sub> *E*<sub>*L*</sub>. For each *L*₀ and *s* > 0, the set ∩<sub>*L*≥*L*₀</sub> *E*<sub>*L*</sub> is covered by *A*<sub>*L*</sub> intervals of length *b*<sup>−*L*</sup> for every *L* ≥ *L*₀, and *A*<sub>*L*</sub>*b*<sup>−*Ls*</sup> → 0, so its *s*-dimensional Hausdorff measure is 0; a countable union has dimension 0. This is a statement about a full-measure set and is compatible with the full topological support of GF-298. ∎

This is an unconditional zero-dimension statement for the limit measure; it does not replace the finite-state dimension statement Dim<sub>FS</sub> = 0 (GF-298, External input: Bourke–Hitchcock–Vinodchandran) that is about the *number* rather than the measure.

## 7. Finite certificates: the extreme discrepancy

Let ν be the limit measure of Corollary 9, *F*(*x*) = ν[0, *x*) (mass strictly below *x*) and *H*(*x*) = *F*(*x*) − *x*. For the five geometric chains *a*<sub>*n*</sub> = *c*<sup>*n*</sup> treated here GF-298 supplies atomlessness (Paper proof: ergodic, full support, atomless), so this agrees with the continuous CDF, and *D*<sub>*N*</sub>(*R*; *b*) → *D*<sub>∞</sub> = sup<sub>*u*<*v*</sub> |ν[*u*, *v*) − (*v* − *u*)| = max *H* − min *H* (with *H*(0) = *H*(1) = 0). The script computes this from the sparse vector *f*<sub>*K*</sub> at depth *L*:

* *F*<sub>*K*</sub>, the CDF of *f*<sub>*K*</sub> on the nodes *k b*<sup>−*L*</sup>, is flat between support words, so *H*<sub>*K*</sub> decreases on every flat stretch, and the maximum and minimum of *H*<sub>*K*</sub> over *all* nodes are attained at the endpoints of support cylinders: at most 2|𝒮| + 2 nodes.
* By Theorem 4(b), |*F* − *F*<sub>*K*</sub>| ≤ τ<sub>*K*</sub>(*L*) at every node.
* Between nodes *F* is monotone, so max *H* ≤ max<sub>nodes</sub> *H* + *b*<sup>−*L*</sup> and min *H* ≥ min<sub>nodes</sub> *H* − *b*<sup>−*L*</sup>.

Hence *D*<sub>∞</sub> ∈ [*d* − 2τ<sub>*K*</sub>(*L*), *d* + 2τ<sub>*K*</sub>(*L*) + 2*b*<sup>−*L*</sup>] with *d* = max<sub>nodes</sub> *H*<sub>*K*</sub> − min<sub>nodes</sub> *H*<sub>*K*</sub>. All arithmetic is exact `Fraction`, and the exact endpoints are rendered **outward**: with *S* = 10<sup>27</sup> the shown lower end is ⌊lo·*S*⌋/*S* and the shown upper end is −⌊−hi·*S*⌋/*S*, and the script asserts shown_lo ≤ lo ≤ hi ≤ shown_hi for every row (truncating both ends loses the upper bound). Results at *L* = 120, *K* = 105 (each shown enclosure has width at most 2·10<sup>−27</sup>; the third column is the number of support cylinders at depth *L*; the script asserts agreement with an independent R5 evaluation):

| (*b*, chain) | *L*, *K* | support | *D*<sub>∞</sub> ∈ |
|---|---|---|---|
| (2, 2<sup>*n*</sup>) | 120, 105 | 11518 | [0.211806683357029269532497753, 0.211806683357029269532497755] |
| (3, 2<sup>*n*</sup>) | 120, 105 | 11662 | [0.374715324615749501953192917, 0.374715324615749501953192918] |
| (2, 3<sup>*n*</sup>) | 120, 105 | 11815 | [0.363157361649048093979959275, 0.363157361649048093979959276] |
| (4, 2<sup>*n*</sup>) | 120, 105 | 11707 | [0.476795557946443100172423594, 0.476795557946443100172423595] |
| (10, 2<sup>*n*</sup>) | 120, 105 | 11810 | [0.684401761380444689521298087, 0.684401761380444689521298088] |

The (2, 2) enclosure lies strictly inside the GF-298 interval (0.211787, 0.211826) and inside the W1-GHJ Q41 interval [0.211806683357029269532497, 0.211806683357029269532498], as the script asserts; the same value holds for the reciprocal Fermat constant 1 − *R*<sub>2,2</sub> by reflection. For (2, 2): max *H* = 0.077727606073857490, min *H* = −0.134079077283171779 = ν[0, *R*] − *R*.

**Observations (finite measurements; both identifications `Open`).** (i) The minimizing node for (2, 2) at *L* = 120 is the 120-digit prefix of *R* itself: *F*(*x*) − *x* is minimal at *x* = *R*, a self-referential extremal point of the same kind as D<sub>∞</sub>(*Y*<sub>2</sub>; 2) = *Y*<sub>2</sub> in GF-279 (there proved via a cylinder-mass floor that fails here, since most *p*(*v*) are doubly-exponentially small). (ii) The maximizing node is the right endpoint of a cylinder whose 120 digits agree to at least 90 places with the digits of *R* following position *u* for exactly the 32 starts *u* < 2<sup>15</sup> with *u* ≡ 502 (mod 1024): the script asserts that the set of matching starts equals that whole residue class, so every start in the class matches and no other start does (the agreement threshold 90 is a finite-measurement choice, and the observation concerns starts below 2<sup>15</sup> only). I have neither a proof of (i) or (ii) nor a closed form for *D*<sub>∞</sub>.

## 8. Controls and falsifications (script)

* **Reflection variants.** The identity *w*<sub>*k*</sub> = *k* + Σ ν(*i*)*b*<sup>*i*</sup> is exact; the 16 variants (counter *k* + 1, no counter, the upper limit *a*<sub>*k*</sub> included, counter *k* − 1) each differ from *w*<sub>*k*</sub> for *k* = 2, …, 5.
* **Hypothesis *a*<sub>1</sub> ≥ 2 is necessary.** For *a* = (1, 2, 4, …), *b* = 2: ⌊2*R*⌋ = 2 ≠ *w*<sub>1</sub> = 1; the prefix law does not extend.
* **The cyclic correction is essential.** At *a*<sub>1</sub> = 2, *m*<sub>1</sub> = 50, *b* = 2, the *linear* count recursion gives occ<sub>10</sub>(*D*<sub>2</sub>) − 50 occ<sub>10</sub>(*D*<sub>1</sub>) = 49, while the cyclic count differs by −1 (≤ 2(*t*<sub>1</sub> + 1)); with the linear recursion the per-level error is of order *m*<sub>*j*</sub>. (A cyclic-boundary defect *O*(*L m*<sub>*j*</sub>) divided by *a*<sub>*j*+1</sub> is *O*(*L*/*a*<sub>*j*</sub>), which is summable, so the cyclic correction is needed for the sharp error 2(*t*<sub>*j*</sub> + *L*), not for convergence.)
* **No chain in the bank is simply normal.** The smallest maximal deviation of a digit frequency from 1/*b* is 1.47·10<sup>−3</sup> (at *a*<sub>1</sub> = 2, *m*<sub>1</sub> = 50, *b* = 2, with ∼ 0.0735/*m*<sub>1</sub> → 0), certified with the tail bound. Whether some chain is *exactly* simply normal in base 2 is `Open`.
* **No small rational shift.** *u*<sub>∞</sub> mod 2<sup>4096</sup> for (2, 2) has no rational reconstruction with numerator and denominator below 2<sup>1000</sup> (Euclidean reconstruction; finite measurement). This rules out only that finite range of candidate shifts and gives no conclusion about a general closed form for *p*<sub>1</sub>.
* **A false bound found and repaired.** The first level-*j*<sub>0</sub> support bound 3*a*<sub>*j*₀−1</sub> failed at the (*n* + 1)! chain (*L* = 13: 19 words against 18) because the last block and its *L* − 1 predecessors contribute *a*′ + *L* − 1 windows, not *a*′; the repaired bound 2*a*<sub>*j*₀−1</sub> + *L* − 1 is checked at 388 pairs.

## 9. Historical priority (provisional; no human literature review has been done)

* The family Σ 1/(*b*<sup>*c*<sup>*n*</sup></sup> − 1), its geometric prefix recursion, carry (counter) law, the digit-1 series and the grid method for the extreme discrepancy are Phase 43 (GF-297; GF-298; [grid proof](../phase43/w3-cross-track-exploitation-sol.md#L23)). **W1-GHJ Q41** ([local edit law and error](w1-general-discovery-sol.md#L127), [binary certificate](w1-general-discovery-sol.md#L152)) already gives the overlapping cyclic-edit law of the word histograms, the geometric-chain discrepancy and a binary enclosure of *D*<sub>∞</sub>(*R*<sub>2,2</sub>; 2); the enclosure here lies inside it and re-computes the same method at greater depth. Theorem 1 and Theorem 3(a) for arbitrary multiplier sequences are routine generalizations of those. The contributions that appear to be distinct are the all-chain reflection identity and *b*-adic duality, the all-chain counting argument (Theorem 5, Corollary 6) and the full-measure dimension-zero conclusion.
* The reflection identity is elementary and I found no statement of it; I make no claim that it is unknown. *p*-adic values of Lambert series are classical objects; the observation that the *b*-adic value at *x* = *b* is the carry counter of the real digits at *x* = 1/*b* is, as far as I know, new.
* Bounded and polylogarithmic counting remainders for Toeplitz-type and odometer-coded sequences (including the ruler sequence, whose digit-sum cousin Σ *s*<sub>2</sub>(*n*)*x*<sup>*n*</sup> is classical) are standard in the theory of Toeplitz words and flows (Jacobs–Keane 1969; Williams 1984; Cassaigne–Karhumäki 1997; Downarowicz 2005 survey) and are not claimed to be new in spirit. The digits of *R* are not a plain Toeplitz word because of carries; Theorem 5 is a self-contained proof for the carry-twisted case, and I have not checked whether it follows from a general theorem for generalized Toeplitz or odometer-coded sequences.
* Existence of the limit measure on the geometric chains, ergodicity, full support, atomlessness and the bounds 0.211787 < *D*<sub>∞</sub>(*R*<sub>2,2</sub>; 2) < 0.211826 are GF-298. The 27-digit enclosure and the other four *D*<sub>∞</sub> values rely on that atomlessness (Paper proof, reviewed) and on Theorem 4 (this note, unreviewed).
* Transcendence and irrationality results for Σ 1/(2<sup>2<sup>*n*</sup></sup> ± 1) (Golomb; Duverney; Coons) are not used.
* Nonnormality of every chain number: Dim<sub>FS</sub> = 0 for (*b*, *c*) is GF-298 with External input; Corollary 8 is an independent elementary route that covers all chains in their defining base but only gives a finite order cap.

## 10. Evidence ledger and scope

| Item | Label |
|---|---|
| Theorem 1 (prefix law, general chains); Theorem 3 (counter law, leading digits, run bound) | **Paper proof**; **Finite certificate** (232 chain levels, 10 chains) |
| Theorem 2 and Corollary 2′ (reflection identity, *b*-adic Lambert duality) | **Paper proof** (integer identity); **Finite certificate**; Phase 43 values *u*<sub>∞</sub> ≡ 100, *t*<sub>*k*</sub> = ν<sub>2</sub>(*k* + 101) reproduced |
| Lemma A, Theorem 4 (local recursion, exact frequencies, ℓ¹ tail 2(*K* + *L* + 1)/2<sup>*K*</sup>) | **Paper proof**; **Finite certificate** (269 brute-force triples; seven Phase 43 tables to 10<sup>−17</sup>) |
| Lemmas B, C, Theorem 5 (polylog counts for all *N*); Remark 5′ (*O*(*K*) strengthening) | **Paper proof**; **Finite certificate** (933,888 triples, all *N* ≤ 2<sup>13</sup>, for every *p*(*v*) in the tail enclosure) |
| Corollaries 6, 7, 8, 9 (support, waiting-time lower bound, chain-uniform nonnormality caps in the defining base, zero Hausdorff dimension of a full-measure carrier) | **Paper proof**; **Finite certificate** for numerical values and caps |
| *D*<sub>∞</sub> enclosures for five (*b*, chain) pairs (*L* = 120, *K* = 105, outward-rounded) | **Finite certificate** (exact arithmetic with directed rounding; depends on Theorem 4 and on GF-298 for existence and atomlessness) |
| Min of *H* at *x* = *R*; maximizer at residue 502 mod 1024; sharpness of *O*(log² *N*); exact waiting-time exponent; existence of an exactly simply normal chain in base 2; uniform-in-window counts and unique ergodicity; any closed form for *p*<sub>1</sub> or *D*<sub>∞</sub> | **Open** |
| Dim<sub>FS</sub> = 0 (not used here) | **External input** (Bourke–Hitchcock–Vinodchandran 2005, as in GF-298) |
| Any claim about human peer review | none; cross-provider AI review is not independent human peer review |

**Scope.** *R* is not one of the fifty roster constants; no benchmark status changes. No Lean declaration is added and no registry entry is edited. Finite measurements (the first 2<sup>21</sup> and 2<sup>24</sup> digits, the residue-502 scan, the 2<sup>4096</sup> reconstruction) are labelled as measurements and never used in a proof.

## 11. Lean-formalizable core, engine integration and escalation hooks

**Lean core (all integer or finite-combinatorial).**

1. *Reflection identity:* with `chain : ℕ → ℕ` increasing divisibility and `ν i = #{n | a n ∣ i}`, `w k = k + ∑_{i=1}^{a k - 1} ν i * b ^ i` (finite geometric sums over divisors; extends the existing `prefix_numerator` and `prefix_counter` in `NormalityChecker/IntrinsicDiscovery.lean`, which cover *a*<sub>*n*</sub> = *c*<sup>*n*</sup>).
2. *Prefix recursion for variable multipliers* (`w (k+1) = Φ k * w k + 1`) and the digit concatenation lemma.
3. *Cyclic step:* if two cyclic words of equal length differ in *r* consecutive positions then their *L*-window counts differ by at most *r* + *L* − 1, and the total variation of the window multiset is at most 2(*r* + *L* − 1).
4. *Mixed-radix inequality:* the arithmetic estimate Σ<sub>*s*≥0</sub>(*i* + *s* + 1)2<sup>−*s*</sup> = 2*i* + 4 and the telescoping of Lemma C into Theorem 5 (pure real arithmetic on integers once Lemma C is stated as a hypothesis).
5. *Support counting* (Corollary 6) as a finite-set cardinality induction.

**Engine integration (spec only; no engine file is changed).** Add an adapter `chain_word_frequency` next to `increment_doubling` in `scripts/arithmetic_engine/discovery.py` with fields `base`, `first_exponent`, `multiplier_rule` (periodic list or named rule: `power c`, `factorial`, `primorial`), `word_length`, `depth`, `mode ∈ {frequencies, support, discrepancy, order-cap}`. Output the table *C*<sub>*K*</sub>, the rational *f*<sub>*K*</sub>(*v*) with the certified ℓ¹ tail, and for `discrepancy` the enclosure of §7. The verifier replays Lemma A against the actual strings *D*<sub>*j*</sub> for *a*<sub>*j*</sub> ≤ 3000 (as the script does) and recomputes the interval from scratch; the budget check is on *K*(*K* + *L*)*L* instead of the 12,000-digit prefix budget.

**Escalation hooks (kept short).**

1. **Lean** the five items above (`lake build` target `ChainLambert.lean`).
2. **Prove the self-referential extremum** min<sub>*x*</sub> (ν[0, *x*] − *x*) = ν[0, *R*] − *R* for (2, 2), which would turn the 20-digit *D*<sub>∞</sub> certificate into the closed series *D*<sub>∞</sub> = ν(*x*\*) − *x*\* − ν[0, *R*] + *R* over the frequencies of prefixes of *R*; identify *x*\* (the residue-502 point).
3. **Uniform windows.** Extend Theorem 5 to windows starting anywhere (needs the overflow cases of the block identity for large multipliers); this gives unique ergodicity and uniform convergence of *D*<sub>*N*</sub>(*x*; *b*) for all *x* in the orbit closure.
4. **Normality order.** Determine the exact normality order of chain constants in their defining base 2 (Corollary 8 gives ≤ 9; the data suggest much less, perhaps 1 or 2) and whether some chain is exactly simply normal in base 2.
5. **Sharp counting remainder.** Decide whether the remainder for (2, 2) is *O*(log *N*), *O*(1) or neither.

**Proposed registry text (not registered; the coordinator assigns the identifier).** *Reflection, exact word frequencies and polylogarithmic counts for divisibility-chain Lambert numbers:* for every chain 2 ≤ *a*<sub>1</sub> | *a*<sub>2</sub> | ⋯ and base *b*, the first *a*<sub>*k*</sub> digits of Σ 1/(*b*<sup>*a*<sub>*n*</sub></sup> − 1) spell *w*<sub>*k*</sub> = *k* + Σ<sub>1≤*i*<*a*<sub>*k*</sub></sub> ν(*i*)*b*<sup>*i*</sup>; the carry counter *u*<sub>∞</sub> is the *b*-adic Lambert value; every word frequency has an exact series whose corrections are computed from *O*(*K* + *L*) residue and head digits with ℓ¹ tail 2(*K* + *L* + 1)/2<sup>*K*</sup>; digit counts have error *O*<sub>*L*</sub>(log²*N*); at most *O*(*K*²) words of fixed length occur in the first *a*<sub>*K*+1</sub> digits; no such number is normal in its defining base *b*; the limit measure is carried by a full-measure set of Hausdorff dimension 0; *D*<sub>∞</sub>(*R*<sub>2,2</sub>; 2) ∈ [0.211806683357029269532497753, 0.211806683357029269532497755] (Finite certificate). Scope: Paper proof with Finite certificates (`scripts/phase44_wildcard_sonnet.py`); Open items listed in §10; priority provisional.

## Replay

```text
python -B scripts/phase44_wildcard_sonnet.py   # prints every check group and ends with ALL CHECKS PASSED (about 40 s)
git diff --check
```

The script contains only exact integer and `Fraction` arithmetic; its AST audit (0 float or complex literals, 0 true divisions, 0 `math` or float calls) runs first. Check groups: Theorems 1–3 on ten chains (including (*n* + 1)! and mixed multipliers, bases 2, 3, 4, 6, 10); negative reflection controls; Lemma A against brute-force cyclic counts; the seven Phase 43 frequency tables; Theorem 5 for all *N* ≤ 2<sup>13</sup>; Corollaries 6–8 including the waiting-time scan and the support-bound regression; the five *D*<sub>∞</sub> enclosures at *L* = 120, *K* = 105 with outward rounding and the two observations; controls, including Σ *t*<sub>*i*</sub> ≤ 2*K*.
