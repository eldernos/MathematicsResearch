# Increment-doubling words: the exact digits of Σ 1/(*b*<sup>*c*<sup>*n*</sup></sup> − 1), a binary digit frequency that is a 2-adic ruler series, and the Fermat-reciprocal complement

**Assignment `W1-W2-Wildcard-Sonnet` (Phase 43, Wave I, Campaign VI, Protected Wildcard Track W #2, `claude-sonnet-5-5`).** Branch `t3/phase43-wildcard-w2-sonnet` from `428e434`. Replay: `python -B scripts/phase43_wildcard_sonnet.py` (exact integers and `Fraction` only; the script embeds an AST audit that rejects float and complex literals, true division, `math` imports and float calls). **Cross-provider AI review is not independent human peer review**, and nothing here has had any review.

## Headline

For integers *b*, *c* ≥ 2 let *R* = *R*<sub>*b*,*c*</sub> = Σ<sub>*n*≥1</sub> 1/(*b*<sup>*c*<sup>*n*</sup></sup> − 1) = Σ<sub>*u*≥1</sub> ν(*u*) *b*<sup>−*u*</sup>, where ν(*u*) is the number of *n* ≥ 1 with *c*<sup>*n*</sup> | *u*. For (*b*, *c*) = (2, 2), *R* = 0.40393… and 1 − *R* = Σ<sub>*n*≥0</sub> 1/(2<sup>2<sup>*n*</sup></sup> + 1), the reciprocal Fermat constant.

1. **Increment-doubling law (Theorem 1).** The first *c*<sup>*k*</sup> base-*b* digits of *R* spell an integer *w*<sub>*k*</sub> with *w*<sub>1</sub> = 1 and
   ```math
   w_{k+1} = (1 + B_k + \cdots + B_k^{\,c-1})\,w_k + 1,\qquad B_k = b^{c^k}.
   ```
   In words: the length-*c*<sup>*k*+1</sup> prefix is the length-*c*<sup>*k*</sup> prefix repeated *c* − 1 times, followed by that prefix **plus one**. For (2, 2) the prefixes are `01`, `0110`, `01100111`, `0110011101101000`, … This is the Thue–Morse recursion with *complement replaced by increment*.
2. **Counter law (Theorem 3).** *w*<sub>*k*</sub> ≡ *w*<sub>*k*₀</sub> + (*k* − *k*₀) (mod *b*<sup>*c*<sup>*k*₀</sup></sup>): the low digits of the length-*c*<sup>*k*</sup> prefix *count the level k*. In particular *w*<sub>*k*</sub> ≡ *k* (mod *b*<sup>*c*</sup>).
3. **Exact frequencies (Theorem 4).** Every finite-word frequency of *R* exists, with error *O*<sub>*L*</sub>(log *N*/√*N*) for words of length *L*. Every digit frequency is an explicit convergent series over the trailing runs of the prefixes. For (2, 2) the frequency of the digit 1 is
   ```math
   p_1 \;=\; 1-\frac12\sum_{k\ge1}\frac{\nu_2(w_k+1)}{2^{k}} \;=\; 0.53701074643456627472\ldots
   ```
   (a rigorous interval of width < 10<sup>−400</sup>), where *w*<sub>*k*</sub> + 1 ranges over the integers ⌊2<sup>2<sup>*k*</sup></sup>*R*⌋ + 1. **The frequency series is built from the digits of the number itself.** It is a "ruler series with a 2-adic shift": *p*<sub>1</sub> = 1 − ½ Σ<sub>*k*≥1</sub> ν<sub>2</sub>(*k* + β) 2<sup>−*k*</sup> with β = 1 + Σ<sub>*k*≥1</sub> 2<sup>2<sup>*k*</sup></sup>*w*<sub>*k*</sub> ∈ ℤ<sub>2</sub>.
4. **Nonnormality with exact frequencies (Theorem 5).** *R*<sub>*b*,*c*</sub> is simply nonnormal for **every** (*b*, *c*): elementary for (*b*, *c*) ≠ (2, 2) (digit 0 is overweight for *b* ≥ 3, digit 1 is underweight for *b* = 2, *c* ≥ 3); for (2, 2) by the interval above (the digit 1 has frequency ≈ 0.53701 ≠ ½). The reciprocal Fermat constant Σ 1/(2<sup>2<sup>*n*</sup></sup> + 1) = 1 − *R*<sub>2,2</sub> has the **bitwise-complementary** expansion (Proposition 6), so its ones-frequency is 1 − *p*<sub>1</sub> = 0.46298925356543372528… Finite-state dimension is 0 for every (*b*, *c*) (External input for the dimension statement only).
5. **Surprise (falsified expectation).** I expected the digits to be "ruler sequence plus carries", i.e. frequency of the binary digit 1 equal to the ruler frequency 1/3 or to ½ by symmetry. Both are false (0.537…). The carries are not a perturbation in base 2: they *are* the structure, and they are governed by a counter. In large bases the naive ruler law is nearly right (Corollary 7: *p*<sub>*j*</sub>(*b*, 2) = 2<sup>−(*j*+1)</sup> up to ≈ 1.25·2<sup>−*b*</sup>, finite certificate for 3 ≤ *b* ≤ 16).

No benchmark status changes and no roster entry is touched.

## §W3 opportunity-selection record

1. **Mathematical observation.** Computing the binary digits of Σ<sub>*n*≥0</sub> 1/(2<sup>2<sup>*n*</sup></sup> − 1) to 2<sup>21</sup> places showed the frequency of 1 settling at 0.537010…, not at any simple rational (29/54 = 0.537037… was ruled out by 2.6·10<sup>−5</sup>), and the last eight bits of every power-of-two prefix `01101000`, `01101001`, `01101010`, … counted upward. The column sums of this Lambert-type series are ν<sub>2</sub>(*u*) + 1 (the ruler sequence), and the "carries" turned out to be a deterministic counter.
2. **Proposed connection to repository tools.** (i) Column-sum and carry analysis of Lambert series (GF digit-mass transfer; GF-42 family), here specialised to the *sparse* exponent set {*c*<sup>*n*</sup>}. (ii) Phase 42 GF-279/GF-280: automatic-type words with self-referential extremal quantities; here the frequency is a series over valuations of the prefixes of the number. (iii) The Phase 42 Kempner–Mahler wildcard (`notes/phase42/w1-wildcard-sonnet.md`): same *b*<sup>−*c*<sup>*n*</sup></sup> exponent set but Lambert-summed, and with a completely different (exactly self-similar rather than polygonal) cluster structure. (iv) Aligned block entropy for Dim<sub>FS</sub> (Bourke–Hitchcock–Vinodchandran, as in Phase 41/42).
3. **Known prior work (provisional attribution; no human literature review has been done).** Irrationality of Σ 1/(2<sup>2<sup>*n*</sup></sup> + 1): Golomb (1963); transcendence: Duverney (2001, per a web search; not used here); irrationality exponent 2: Coons (not used here). Closed forms Σ<sub>*k*</sub> *s*<sub>2</sub>(*k*)2<sup>−*k*</sup> = 2 Σ 1/(2<sup>2<sup>*n*</sup></sup> + 1) and the Fermat–Lambert relation are classical. Nonnormality and disjunctivity of the reciprocal Fermat constant: Captain Sude (Sept 2026, Lean repository `reciprocal-Fermat-constant-Nonnormal`, as recorded in `notes/phase18/sources.md` and `notes/phase25/historical-provenance-lambert.md`; I did not open that repository). MathWorld (page "Reciprocal Fermat Constant") cites a 2026 claim, labelled AI-generated there, of disjunctivity and base-2 nonnormality; I cannot verify it. I found no statement in the repository registry, atlas or notes, nor in one web search, of the exact prefix recursion, the counter law, the existence of all block frequencies, or the value 0.53701… The searches over the repository covered "Fermat", "Golomb", "ruler", "digit sum" and the Lambert registry entries. This is not a claim of priority.
4. **Exact target theorem.** Theorems 1–5 and Proposition 6 below: for every (*b*, *c*) the exact prefix recursion, counter law, existence of all word frequencies, an explicit series for digit frequencies, and simple nonnormality with an explicit gap.
5. **Weakest useful intermediate result.** Theorem 1 alone (an integer recursion, verified by interval arithmetic) already reduces every digit statement to the integers *w*<sub>*k*</sub>. Lemma 2 plus Theorem 3 then reduce frequencies to the run structure of *w*<sub>*k*</sub>.
6. **Counterexamples and falsifications tested.** (a) "Digits are ruler plus small carries, so frequency of 1 is 1/3" (false: 0.537…). (b) "Frequency is ½ by a Thue–Morse-type symmetry" (false). (c) "Frequency is a small rational such as 29/54" (excluded by the certified interval). (d) Wrong recursions [*w*][*w* + 2], [*w*][*w* − 1], Thue–Morse complement and plain repetition all reproduce different digits (script). (e) The counter law cannot be taken modulo twice the stated modulus (fails for *k*₀ ∈ {1, 3, 5}). (f) Lemma 2 is a digit statement only while *w*<sub>*k*</sub> + *J* < *B*<sub>*k*</sub>: for (2, 2) at *k* = 1, *J* = 3 the block *w*<sub>1</sub> + ν(8) = 4 equals *B*<sub>1</sub> and overflows. (g) Nonnormality was *not* assumed from dimension: simple nonnormality is proved directly.
7. **Eventual research outcome and escalation / manuscript potential.** A complete paper-level structure theory for a classical family, with a Lean-friendly core (Theorems 1 and 3 and Lemma 2 are integer identities). Manuscript candidate: "Increment-doubling words and the digits of Lambert series with power-of-*c* exponents". Escalation hooks are in §10.

## 1. Setup and notation

Fix *b*, *c* ≥ 2. Let ν(*m*) = #{*n* ≥ 1 : *c*<sup>*n*</sup> | *m*}, γ(*m*) = ν(*m*) + 1, *B*<sub>*k*</sub> = *b*<sup>*c*<sup>*k*</sup></sup> and Φ<sub>*k*</sub> = 1 + *B*<sub>*k*</sub> + ⋯ + *B*<sub>*k*</sub><sup>*c*−1</sup> = (*B*<sub>*k*</sub><sup>*c*</sup> − 1)/(*B*<sub>*k*</sub> − 1). Put *w*<sub>1</sub> = 1 and *w*<sub>*k*+1</sub> = Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1. Since *b*<sup>*c*<sup>*n*+*j*</sup></sup> = *B*<sub>*n*</sub><sup>*c*<sup>*j*</sup></sup>, expanding each 1/(*B* − 1) as a geometric series gives

```math
R=\sum_{n\ge1}\frac{1}{b^{c^n}-1}=\sum_{u\ge1}\nu(u)\,b^{-u}.
```

For an integer *w* with 0 ≤ *w* < *B*<sub>*k*</sub> write it as a string of exactly *c*<sup>*k*</sup> base-*b* digits (leading zeros kept). Write *w* + 1 for the increment of that string (no overflow occurs when the first digit is not *b* − 1). For such a string let *t* be the length of its trailing run of the digit *b* − 1 and *e* the digit just before that run; set *t*<sub>*k*</sub>, *e*<sub>*k*</sub> for *w*<sub>*k*</sub>.

## 2. The prefix law

**Theorem 1 (Paper proof; Finite certificate for 47 (*b*, *c*, *k*) triples).** For every *k* ≥ 1, ⌊*B*<sub>*k*</sub>*R*⌋ = *w*<sub>*k*</sub>. That is, the first *c*<sup>*k*</sup> base-*b* digits of *R* spell *w*<sub>*k*</sub>, the string *w*<sub>*k*</sub> has first digit 0, and the length-*c*<sup>*k*+1</sup> prefix is (prefix)<sup>*c*−1</sup> followed by (prefix + 1).

*Proof.* Let *P*<sub>*k*</sub> = Σ<sub>*n*=1</sub><sup>*k*−1</sup> 1/(*b*<sup>*c*<sup>*n*</sup></sup> − 1) and *Q*<sub>*k*</sub> = Σ<sub>*n*≥*k*</sub> 1/(*b*<sup>*c*<sup>*n*</sup></sup> − 1). Because *b*<sup>*c*<sup>*n*</sup></sup> − 1 divides *B*<sub>*k*</sub> − 1 for *n* ≤ *k*, the number *a*<sub>*k*</sub> = (*B*<sub>*k*</sub> − 1)*P*<sub>*k*</sub> is an integer. The tail is *Q*<sub>*k*</sub> = Σ<sub>*m*≥1</sub> γ(*m*) *B*<sub>*k*</sub><sup>−*m*</sup>. Then

```math
B_kR = B_kP_k + B_kQ_k = a_k + P_k + \gamma(1) + E_k,\qquad E_k=\sum_{m\ge2}\gamma(m)B_k^{\,1-m},
```

using *B*<sub>*k*</sub>*P*<sub>*k*</sub> = *a*<sub>*k*</sub> + *P*<sub>*k*</sub>. Since γ(1) = 1, ⌊*B*<sub>*k*</sub>*R*⌋ = *a*<sub>*k*</sub> + 1 as soon as 0 ≤ *P*<sub>*k*</sub> + *E*<sub>*k*</sub> < 1. Now *P*<sub>*k*</sub> ≤ *R* ≤ *R*<sub>2,2</sub> < 0.41. Also γ(*m*) ≤ *m*, so *E*<sub>*k*</sub> ≤ Σ<sub>*j*≥1</sub> (*j* + 1)*B*<sub>*k*</sub><sup>−*j*</sup> = (2*B*<sub>*k*</sub> − 1)/(*B*<sub>*k*</sub> − 1)<sup>2</sup>. For *k* ≥ 2, *B*<sub>*k*</sub> ≥ 16 gives *E*<sub>*k*</sub> ≤ 31/225 and the sum is below 0.55. For *k* = 1, *P*<sub>1</sub> = 0 and *B*<sub>1</sub> = *b*<sup>*c*</sup> ≥ 4 give *E*<sub>1</sub> ≤ 7/9 < 1. Set *w*<sub>*k*</sub> := *a*<sub>*k*</sub> + 1. Then *a*<sub>1</sub> = 0, so *w*<sub>1</sub> = 1.

For the recursion, *P*<sub>*k*+1</sub> = *P*<sub>*k*</sub> + 1/(*B*<sub>*k*</sub> − 1) and *B*<sub>*k*+1</sub> = *B*<sub>*k*</sub><sup>*c*</sup>, so

```math
a_{k+1}=(B_k^{c}-1)P_k+\frac{B_k^c-1}{B_k-1}=\Phi_k(B_k-1)P_k+\Phi_k=\Phi_k(a_k+1).
```

Hence *w*<sub>*k*+1</sub> = Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1. The first digit of *R* is 0: for *b* = 2, *R* < 0.41 < ½, and for *b* ≥ 3 the terms decrease by a factor of at least 2, so *R* ≤ 2/(*b*<sup>*c*</sup> − 1) ≤ 2/(*b*<sup>2</sup> − 1) < 1/*b*. Since Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1 = *w*<sub>*k*</sub>*B*<sub>*k*</sub><sup>*c*−1</sup> + ⋯ + *w*<sub>*k*</sub>*B*<sub>*k*</sub> + (*w*<sub>*k*</sub> + 1) and *w*<sub>*k*</sub> + 1 < *B*<sub>*k*</sub> (the string *w*<sub>*k*</sub> does not consist of the digit *b* − 1 only, its first digit being 0), this is the stated concatenation. ∎

The script certifies ⌊*B*<sub>*k*</sub>*R*⌋ = *w*<sub>*k*</sub> by exact interval arithmetic on the series (tail ≤ 2/(*b*<sup>*c*<sup>*J*+1</sup></sup> − 1)) for ten (*b*, *c*) pairs and *k* up to 8, and independently by extracting digits of a long exact partial sum.

## 3. The block identity

**Lemma 2 (Paper proof; Finite certificate, 136 cases).** For *k* ≥ 1 and *J* ≥ 0, as an integer identity,
```math
w_{k+J}=\sum_{m=1}^{c^{J}}\bigl(w_k+\nu(m)\bigr)\,B_k^{\,c^J-m}.
```
If *w*<sub>*k*</sub> + *J* < *B*<sub>*k*</sub> (in particular if *J* < *B*<sub>*k*</sub>/*b*, since *w*<sub>*k*</sub> < *B*<sub>*k*</sub>/*b*), then every coefficient is a *c*<sup>*k*</sup>-digit base-*b* string: the *m*-th block of length *c*<sup>*k*</sup> of the prefix of length *c*<sup>*k*+*J*</sup> is *w*<sub>*k*</sub> + ν(*m*).

*Proof.* Induct on *J*; *J* = 0 is trivial. By Theorem 1, *w*<sub>*k*+*J*+1</sub> = Σ<sub>*s*=0</sub><sup>*c*−1</sup> *B*<sub>*k*</sub><sup>*sc*<sup>*J*</sup></sup>*w*<sub>*k*+*J*</sub> + 1. Insert the induction hypothesis. Copy *s* puts the block *m*′ ∈ [1, *c*<sup>*J*</sup>] at block index *m* = (*c* − 1 − *s*)*c*<sup>*J*</sup> + *m*′, with coefficient *w*<sub>*k*</sub> + ν(*m*′), and the "+1" is added to the block *m* = *c*<sup>*J*+1</sup>. It remains to check ν(*m*) = ν(*m*′) for *m* = *tc*<sup>*J*</sup> + *m*′ with 0 ≤ *t* ≤ *c* − 1, 1 ≤ *m*′ < *c*<sup>*J*</sup>: for *n* ≤ *J*, *c*<sup>*n*</sup> | *tc*<sup>*J*</sup>, so *c*<sup>*n*</sup> | *m* ⇔ *c*<sup>*n*</sup> | *m*′; for *n* > *J* neither is divisible, since *c*<sup>*J*</sup> ∤ *m*′. For *m*′ = *c*<sup>*J*</sup> and *m* = (*t* + 1)*c*<sup>*J*</sup> with *t* + 1 < *c*, ν(*m*) = *J* = ν(*c*<sup>*J*</sup>). For *m* = *c*<sup>*J*+1</sup>, ν = *J* + 1 = ν(*c*<sup>*J*</sup>) + 1, matching the added 1. ∎

## 4. The counter law and the run bound

**Theorem 3 (Paper proof; Finite certificate, 241 congruences and run bounds, 68 leading-digit checks).**
* (a) For 1 ≤ *k*<sub>0</sub> ≤ *k*: *w*<sub>*k*</sub> ≡ *w*<sub>*k*₀</sub> + (*k* − *k*₀) (mod *B*<sub>*k*₀</sub>). In particular *w*<sub>*k*</sub> ≡ *k* (mod *b*<sup>*c*</sup>), so the last digit of the prefix *w*<sub>*k*</sub> is *k* mod *b*.
* (b) The integers *w*<sub>*k*</sub> − *k* converge in the *b*-adic integers ℤ<sub>*b*</sub> to *u*<sub>∞</sub> = Σ<sub>*k*≥1</sub> (Φ<sub>*k*</sub> − 1)*w*<sub>*k*</sub>. For *c* = 2, *u*<sub>∞</sub> = Σ<sub>*k*≥1</sub> *b*<sup>2<sup>*k*</sup></sup>*w*<sub>*k*</sub> has the prefix *w*<sub>*k*</sub> as its digit block at positions [2<sup>*k*</sup>, 2<sup>*k*+1</sup>) (the blocks do not overlap).
* (c) *t*<sub>*k*</sub> = max{*t* : *b*<sup>*t*</sup> | *u*<sub>∞</sub> + *k* + 1} and *e*<sub>*k*</sub> is the corresponding digit of *u*<sub>∞</sub> + *k*. For (*b*, *c*) = (2, 2), *t*<sub>*k*</sub> = ν<sub>2</sub>(*k* + 101) for 3 ≤ *k* < 155, and *t*<sub>*k*</sub> = ν<sub>2</sub>(*u*<sub>∞</sub> + 1 + *k*) for all *k*, where *u*<sub>∞</sub> ≡ 100 (mod 256).
* (d) Let ρ(*w*) be the longest run of the digit *b* − 1 in the digit string of *w*. Then ρ(*w*<sub>*k*</sub>) ≤ *k*, so *t*<sub>*k*</sub> ≤ *k*.

*Proof.* (a) *w*<sub>*j*+1</sub> − *w*<sub>*j*</sub> − 1 = (Φ<sub>*j*</sub> − 1)*w*<sub>*j*</sub> is divisible by *B*<sub>*j*</sub>, and *B*<sub>*k*₀</sub> | *B*<sub>*j*</sub> for *j* ≥ *k*₀. Sum over *j* = *k*₀, …, *k* − 1. (b) Follows because *B*<sub>*j*</sub> → 0 *b*-adically. For *c* = 2, *w*<sub>*k*</sub> < *b*<sup>2<sup>*k*</sup></sup>, so *b*<sup>2<sup>*k*</sup></sup>*w*<sub>*k*</sub> occupies digits [2<sup>*k*</sup>, 2<sup>*k*+1</sup>). (c) *w*<sub>*k*</sub> ≡ *u*<sub>∞</sub> + *k* (mod *B*<sub>*k*</sub>), and the digit string of *w*<sub>*k*</sub> has a trailing run of *t*<sub>*k*</sub> < *c*<sup>*k*</sup> digits *b* − 1 (it is not all (*b* − 1)s, its first digit being 0), so *w*<sub>*k*</sub> + 1 has exactly *t*<sub>*k*</sub> trailing zeros (the digit *e*<sub>*k*</sub> + 1 ≤ *b* − 1 above them is nonzero) and 1 ≤ *w*<sub>*k*</sub> + 1 < *B*<sub>*k*</sub>. Thus *v*<sub>*b*</sub>(*w*<sub>*k*</sub> + 1) = *t*<sub>*k*</sub> < *c*<sup>*k*</sup>, and since *w*<sub>*k*</sub> + 1 ≡ *u*<sub>∞</sub> + *k* + 1 (mod *b*<sup>*c*<sup>*k*</sup></sup>), *t*<sub>*k*</sub> = max{*t* : *b*<sup>*t*</sup> | *u*<sub>∞</sub> + *k* + 1}. For (2, 2), *w*<sub>3</sub> = 103 gives *w*<sub>*k*</sub> + 1 ≡ *k* + 101 (mod 256). (d) *Increment step.* The increment changes digits only in the trailing run (turned into 0s, not a (*b* − 1)-run for *b* ≥ 2) and in the digit *e* ↦ *e* + 1, which can extend at most one existing run directly above it, by one digit. So ρ(*w*<sub>*k*</sub> + 1) ≤ ρ(*w*<sub>*k*</sub>) + 1.

*Leading digits.* By Theorem 1, *w*<sub>*k*</sub> = ⌊*B*<sub>*k*</sub>*R*⌋ ≤ *B*<sub>*k*</sub>*R*, so *w*<sub>*k*</sub> + 1 < *B*<sub>*k*</sub>/*b* follows from *R* + 1/*B*<sub>*k*</sub> < 1/*b*, and then *w*<sub>*k*</sub> and *w*<sub>*k*</sub> + 1 both have first digit 0. Let *k* ≥ 2, so *B*<sub>*k*</sub> ≥ *b*<sup>*c*²</sup>. For (*b*, *c*) = (2, 2): *R* < 0.41 and 1/*B*<sub>*k*</sub> ≤ 1/16 give *R* + 1/*B*<sub>*k*</sub> < 0.4725 < ½. For *b* = 2, *c* ≥ 3: the first term is 1/(2<sup>*c*</sup> − 1) ≤ 1/7 and the terms with *n* ≥ 2 sum to at most 2/(2<sup>*c*²</sup> − 1) ≤ 2/511 (each term is less than half of the previous one), so *R* < 0.147 and *R* + 1/*B*<sub>*k*</sub> < 0.149 < ½. For *b* ≥ 3: *R* ≤ 2/(*b*<sup>2</sup> − 1) ≤ 9/(4*b*<sup>2</sup>) ≤ 3/(4*b*) and 1/*B*<sub>*k*</sub> ≤ *b*<sup>−4</sup> < 1/(4*b*), so *R* + 1/*B*<sub>*k*</sub> < 1/*b*. For *k* = 1 the same conclusion holds exactly when (*b*, *c*) ≠ (2, 2): *w*<sub>1</sub> + 1 = 2 < *b*<sup>*c*−1</sup> = *B*<sub>1</sub>/*b* unless (*b*, *c*) = (2, 2), where *w*<sub>1</sub> + 1 = 10<sub>2</sub> begins with the digit 1 = *b* − 1.

*Induction.* If *w*<sub>*k*</sub> and *w*<sub>*k*</sub> + 1 both begin with 0, then in the concatenation [*w*<sub>*k*</sub>]<sup>*c*−1</sup>[*w*<sub>*k*</sub> + 1] of Theorem 1 every block begins with 0 ≠ *b* − 1, so no run of the digit *b* − 1 crosses a block boundary and ρ(*w*<sub>*k*+1</sub>) = max(ρ(*w*<sub>*k*</sub>), ρ(*w*<sub>*k*</sub> + 1)) ≤ ρ(*w*<sub>*k*</sub>) + 1. This applies for every *k* ≥ 2 and for *k* = 1 when (*b*, *c*) ≠ (2, 2). Base: *w*<sub>1</sub> is the string 0⋯01, so ρ(*w*<sub>1</sub>) ≤ 1. For (*b*, *c*) = (2, 2) the boundary at *k* = 1 is genuine, since *w*<sub>2</sub> = 01|10<sub>2</sub> has a run of two 1s across it; so the induction starts from the direct check ρ(*w*<sub>2</sub>) = ρ(0110<sub>2</sub>) = 2 ≤ 2, and then proceeds for *k* ≥ 2. Hence ρ(*w*<sub>*k*</sub>) ≤ *k* for all *k* ≥ 1, and *t*<sub>*k*</sub> ≤ ρ(*w*<sub>*k*</sub>) ≤ *k*. ∎

For (2, 2) the script computes *t*<sub>1</sub>, …, *t*<sub>16</sub> = 1, 0, 3, 0, 1, 0, 2, 0, 1, 0, 4, 0, 1, 0, 2, 0 and confirms the valuation formula. It also checks (*w*<sub>*k*</sub> + 1)*b* < *B*<sub>*k*</sub> for all *k* ≥ 2 on 68 triples (*b*, *c*, *k*), the exact inequalities used in the proof of (d), the failure at *k* = 1 exactly for (2, 2), and ρ(*w*<sub>1</sub>) = 1, ρ(*w*<sub>2</sub>) = 2 directly for (2, 2).

## 5. Exact frequencies

**Theorem 4 (Paper proof; Finite certificate for values).** Let δ<sub>*j*</sub>(*k*) = [*j* = 0]*t*<sub>*k*</sub> − [*j* = *b* − 1]*t*<sub>*k*</sub> − [*j* = *e*<sub>*k*</sub>] + [*j* = *e*<sub>*k*</sub> + 1].

* (a) **Digit counts.** The count *N*<sub>*j*</sub>(*w*<sub>*k*</sub>) of the digit *j* among the *c*<sup>*k*</sup> digits satisfies *N*<sub>*j*</sub>(*w*<sub>*k*+1</sub>) = *c*·*N*<sub>*j*</sub>(*w*<sub>*k*</sub>) + δ<sub>*j*</sub>(*k*), *N*<sub>0</sub>(*w*<sub>1</sub>) = *c* − 1, *N*<sub>1</sub>(*w*<sub>1</sub>) = 1. Hence the limit frequency of the digit *j* exists and
```math
p_j=\frac{c-1}{c}[j=0]+\frac1c[j=1]+\sum_{k\ge1}\frac{\delta_j(k)}{c^{k+1}},\qquad |\delta_j(k)|\le k+1 .
```
The tail after *K* terms is bounded by Σ<sub>*i*>*K*</sub>(*i* + 1)*c*<sup>−(*i*+1)</sup>, which is exact in `Fraction` arithmetic.
* (b) **All words, all N.** For every word *v* of length *L* the limiting frequency *f*(*v*) of *v* in the digits of *R* exists, and |frequency in the first *N* digits − *f*(*v*)| = *O*(*L* log *N*/√*N*).
* (c) For (2, 2) the digit-1 frequency is *p*<sub>1</sub> = 1 − ½ Σ<sub>*k*≥1</sub> *t*<sub>*k*</sub>2<sup>−*k*</sup>.

*Proof.* (a) Theorem 1 writes *w*<sub>*k*+1</sub> as (*c* − 1) copies of *w*<sub>*k*</sub> followed by *w*<sub>*k*</sub> + 1, which changes the digit counts only by the loss of the *t*<sub>*k*</sub> trailing (*b* − 1)s, the gain of *t*<sub>*k*</sub> zeros, and the replacement *e*<sub>*k*</sub> ↦ *e*<sub>*k*</sub> + 1. Dividing by *c*<sup>*k*+1</sup> and telescoping from *N*<sub>*j*</sub>(*w*<sub>1</sub>)/*c* gives the series; |δ<sub>*j*</sub>(*k*)| ≤ *t*<sub>*k*</sub> + 1 ≤ *k* + 1 by Theorem 3(d). The frequency over the first *c*<sup>*k*</sup> digits converges to *p*<sub>*j*</sub> at rate *O*(*k c*<sup>−*k*</sup>). The extension to all *N* is part (b).

(b) For a word *v* of length *L* and a digit string *s*, let *O*<sub>*v*</sub>(*s*) count occurrences. Then *O*<sub>*v*</sub>(*w*<sub>*k*+1</sub>) = (*c* − 1)*O*<sub>*v*</sub>(*w*<sub>*k*</sub>) + *O*<sub>*v*</sub>(*w*<sub>*k*</sub> + 1) + *S*, where 0 ≤ *S* ≤ (*c* − 1)(*L* − 1) counts occurrences across the *c* − 1 block boundaries. The increment changes *t*<sub>*k*</sub> + 1 digits, and each lies in at most *L* windows, so

```math
\bigl|O_v(w_{k+1})-c\,O_v(w_k)\bigr|\le L(t_k+1)+(c-1)(L-1)\le C_L\,(k+1).
```

(The script verifies this on 751 words.) Hence *O*<sub>*v*</sub>(*w*<sub>*k*</sub>)/*c*<sup>*k*</sup> is Cauchy with limit *f*(*v*) and |*O*<sub>*v*</sub>(*w*<sub>*k*</sub>)/*c*<sup>*k*</sup> − *f*(*v*)| ≤ *C*<sub>*L*</sub>′ *k c*<sup>−*k*</sup>. Now take *N* with *c*<sup>2*k*</sup> ≤ *N* < *c*<sup>2*k*+2</sup>, *k* ≥ 2. By Theorem 1 the first *c*<sup>*k*+*J*</sup> digits form *w*<sub>*k*+*J*</sub> with *J* = *k* + 2 < *B*<sub>*k*</sub>/*b*, and by Lemma 2 the first *M* = ⌊*N*/*c*<sup>*k*</sup>⌋ blocks are *w*<sub>*k*</sub> + ν(*m*). Adding ν(*m*) ≤ log<sub>*c*</sub> *N* to *w*<sub>*k*</sub> changes only digits below position *s* = ⌈log<sub>*b*</sub>(ν + 1)⌉ and the carry ripple through a (*b* − 1)-run above it, of length ≤ *k* by Theorem 3(d). So *O*<sub>*v*</sub>(*w*<sub>*k*</sub> + ν(*m*)) differs from *O*<sub>*v*</sub>(*w*<sub>*k*</sub>) by at most *L*(*k* + *s* + 2). Summing over the *M* blocks, adding at most (*L* − 1)*M* straddling occurrences and one partial block of length < *c*<sup>*k*</sup>:

```math
\Bigl|\tfrac1N O_v(\text{prefix}_N)-f(v)\Bigr| = O_L\Bigl(\tfrac{k+\log\log N}{c^{k}}+\tfrac{c^k}{N}\Bigr)=O_L\Bigl(\tfrac{\log N}{\sqrt N}\Bigr).
```

(c) For *b* = 2 the digit before the trailing run of 1s is *e* = 0, so δ<sub>1</sub>(*k*) = 1 − *t*<sub>*k*</sub>, and Σ<sub>*k*≥1</sub>2<sup>−(*k*+1)</sup> = ½. ∎

**Certified values** (script; each is an interval of width < 10<sup>−400</sup>, truncated here; sums equal 1 within the intervals):

| (*b*, *c*) | digit frequencies *p*<sub>0</sub>, *p*<sub>1</sub>, … |
|---|---|
| (2, 2) | 0.462989253565433725, 0.537010746434566274 |
| (2, 3) | 0.637804854821747528, 0.362195145178252471 |
| (2, 4) | 0.737270161448342297, 0.262729838551657702 |
| (3, 2) | 0.448140892745142485, 0.393354023943442065, 0.158505083311415448 |
| (3, 3) | 0.655268776080065254, 0.266487140452671141, 0.078244083467263603 |
| (4, 2) | 0.470847638666361486, 0.325246051960921978, 0.137010757144772330, 0.066895552227944203 |
| (10, 2) | 0.499512196053274682, 0.251219988102320934, 0.125123142381312502, 0.062561095749572415, 0.031280547410488274, … |

The continued fraction of *p*<sub>1</sub>(2, 2) begins [0; 1, 1, 6, 3, 1, 12, 3, 1, 1, 21, 6, …] (60 partial quotients are certified by the agreeing endpoints). The 2-block frequencies of (2, 2) in the first 2<sup>15</sup> digits are 00: 0.18478, 01: 0.27820, 10: 0.27817, 11: 0.25882 (a **finite measurement** only; their limits exist by Theorem 4(b)).

## 6. Nonnormality and dimension

**Theorem 5 (Paper proof; (2, 2) by certified interval).** For every (*b*, *c*) with *b*, *c* ≥ 2, *R*<sub>*b*,*c*</sub> is not simply normal in base *b*, hence not normal.

* (a) *b* ≥ 3: *p*<sub>0</sub> ≥ (*c* − 1)/*c* − 1/(*c*(*c*<sup>*b*</sup> − 1)) ≥ 3/7 > 1/*b*.
* (b) *b* = 2, *c* ≥ 3: *p*<sub>1</sub> ≤ 1/*c* + 1/(*c*(*c*<sup>2</sup> − 1)) ≤ 3/8 < ½.
* (c) (2, 2): *p*<sub>1</sub> = 0.5370107464345662747… ≠ ½.
* (d) (External input: Bourke–Hitchcock–Vinodchandran 2005, aligned block entropy.) The finite-state dimension and finite-state strong dimension of *R*<sub>*b*,*c*</sub> are 0.

*Proof.* (a) δ<sub>0</sub>(*k*) = *t*<sub>*k*</sub> − [*e*<sub>*k*</sub> = 0]. If *t*<sub>*k*</sub> ≥ 1 this is ≥ 0. If *t*<sub>*k*</sub> = 0 then *e*<sub>*k*</sub> is the last digit of *w*<sub>*k*</sub>, which is *k* mod *b* by Theorem 3(a), so δ<sub>0</sub>(*k*) = −1 only when *b* | *k* and is 0 otherwise. Hence *p*<sub>0</sub> ≥ (*c* − 1)/*c* − Σ<sub>*i*≥1</sub>*c*<sup>−(*ib*+1)</sup> = (*c* − 1)/*c* − 1/(*c*(*c*<sup>*b*</sup> − 1)) ≥ ½ − 1/14 = 3/7. (b) δ<sub>1</sub>(*k*) = 1 − *t*<sub>*k*</sub> ≤ 0 for odd *k*, since the last bit is *k* mod 2 = 1 forces *t*<sub>*k*</sub> ≥ 1. For even *k* the last bit is 0, *t*<sub>*k*</sub> = 0 and δ<sub>1</sub>(*k*) = 1. So *p*<sub>1</sub> ≤ 1/*c* + Σ<sub>*k* even ≥ 2</sub>*c*<sup>−(*k*+1)</sup> = 1/*c* + 1/(*c*(*c*<sup>2</sup> − 1)); at *c* = 3 this is 3/8. (c) is the interval of §5: the exact partial sum to *K* = 1500 terms with tail bound < 2<sup>−1490</sup> excludes ½; this has no shorter human proof here (the exact series is the proof, evaluated by the script). (d) The input is the Bourke–Hitchcock–Vinodchandran characterization: dim<sub>FS</sub> and Dim<sub>FS</sub> are the limits as ℓ → ∞ of the liminf and limsup over *n* of *H*<sub>ℓ</sub>/(ℓ log *b*), where *H*<sub>ℓ</sub> is the entropy of the empirical law of the ⌊*n*/ℓ⌋ aligned ℓ-blocks of the prefix of length *n* (here ℓ runs along *c*<sup>*r*</sup>). It therefore suffices to show that *H*<sub>*c*<sup>*r*</sup></sub>/(*c*<sup>*r*</sup> log *b*) → 0 as *r* → ∞ **uniformly in the number *M* of aligned blocks**. Lemma 2 gives the blocks as *w*<sub>*r*</sub> + ν(*m*) only while *w*<sub>*r*</sub> + ν(*m*) < *B*<sub>*r*</sub>; for fixed *r* and *M* → ∞ this fails (ν(*m*) reaches *B*<sub>*r*</sub> − *w*<sub>*r*</sub> as soon as *M* ≥ *c*<sup>*B*<sub>*r*</sub> − *w*<sub>*r*</sub></sup>), and carries then corrupt a positive proportion of the blocks. The proof below controls the carries exactly.

Fix *r* ≥ 2 (so *B*<sub>*r*</sub> ≥ 16 and *w*<sub>*r*</sub> < *B*<sub>*r*</sub>/*b* ≤ *B*<sub>*r*</sub>/2), write *B* = *B*<sub>*r*</sub>, and let *M* ≥ 1. Choose *J* ≥ 0 with *c*<sup>*J*−1</sup> < *M* ≤ *c*<sup>*J*</sup>, and put *n* = *c*<sup>*J*</sup> and *a*<sub>*m*</sub> = *w*<sub>*r*</sub> + ν(*m*) ≥ 0. By Theorem 1 the first *c*<sup>*r*+*J*</sup> digits of *R* spell *w*<sub>*r*+*J*</sub> < *B*<sup>*n*</sup>, and by Lemma 2 (as an integer identity) *w*<sub>*r*+*J*</sub> = Σ<sub>*m*=1</sub><sup>*n*</sup> *a*<sub>*m*</sub>*B*<sup>*n*−*m*</sup>. The aligned *c*<sup>*r*</sup>-blocks of the first *M* blocks are therefore the first *M* base-*B* digits *D*<sub>1</sub>, …, *D*<sub>*M*</sub> of this sum. Compute them from the units digit upward: κ<sub>*n*+1</sub> = 0 and, for *m* = *n*, …, 1, *a*<sub>*m*</sub> + κ<sub>*m*+1</sub> = *Bκ*<sub>*m*</sub> + *D*<sub>*m*</sub> with 0 ≤ *D*<sub>*m*</sub> < *B*, where κ<sub>*m*</sub> ≥ 0 is the carry out of position *m* (κ<sub>1</sub> = 0 because the sum is below *B*<sup>*n*</sup>). Then *D*<sub>*m*</sub> = *a*<sub>*m*</sub> whenever κ<sub>*m*</sub> = κ<sub>*m*+1</sub> = 0.

*Carry balance.* If κ<sub>*m*</sub> ≥ 1 then *Bκ*<sub>*m*</sub> ≤ *a*<sub>*m*</sub> + κ<sub>*m*+1</sub> ≤ (*B*/2)κ<sub>*m*</sub> + ν(*m*) + κ<sub>*m*+1</sub>, using *w*<sub>*r*</sub> < *B*/2 ≤ (*B*/2)κ<sub>*m*</sub>. Hence (*B*/2)κ<sub>*m*</sub> ≤ ν(*m*) + κ<sub>*m*+1</sub> for every *m* (trivially if κ<sub>*m*</sub> = 0). Summing over 1 ≤ *m* ≤ *n* and using κ<sub>*n*+1</sub> = 0,
```math
\Bigl(\frac{B}{2}-1\Bigr)\sum_{m=1}^{n}\kappa_m\;\le\;\sum_{m=1}^{n}\nu(m)=\sum_{i=1}^{J}c^{J-i}\le\frac{c^J}{c-1}.
```
The blocks *D*<sub>*m*</sub> with *m* ≤ *M* that differ from *a*<sub>*m*</sub> have κ<sub>*m*</sub> ≥ 1 or κ<sub>*m*+1</sub> ≥ 1, and each index *j* with κ<sub>*j*</sub> ≥ 1 accounts for at most the two blocks *j* − 1 and *j*. So the number of such blocks is at most 2*c*<sup>*J*</sup>/((*c* − 1)(*B*/2 − 1)), and since *c*<sup>*J*</sup> < *cM* the **affected fraction** among the first *M* blocks is at most
```math
\delta_r=\frac{2c}{(c-1)(B_r/2-1)}=O(B_r^{-1}).
```

*Entropy.* Let *U* be the set of unaffected indices ≤ *M*, with |*U*| ≥ (1 − δ<sub>*r*</sub>)*M*; take *r* so large that δ<sub>*r*</sub> ≤ ½. On *U* the block *D*<sub>*m*</sub> = *w*<sub>*r*</sub> + ν(*m*) is an injective function of ν(*m*), and the sum of ν(*m*) over *m* ≤ *M* is ≤ *M*/(*c* − 1) (the number of *m* ≤ *M* with ν(*m*) ≥ *j* is ≤ *M*/*c*<sup>*j*</sup>), so the empirical law of ν on *U* has mean at most 1/((1 − δ<sub>*r*</sub>)(*c* − 1)) ≤ 2. A law on {0, 1, 2, …} with mean at most 2 has entropy at most *H*′ = 3 log 3 − 2 log 2 (the maximum for mean μ is (μ + 1)log(μ + 1) − μ log μ, increasing in μ). Split the empirical block law as a mixture of its restrictions to *U* and to the affected set; the latter takes values in {0, …, *B* − 1} and has weight α ≤ δ<sub>*r*</sub>. The entropy of a mixture is at most the entropy of the splitting indicator plus the weighted entropies, so
```math
\frac{H_{c^r}(R\restriction Mc^r)}{c^r\log b}\;\le\;\frac{h_2(\delta_r)+H'}{c^r\log b}+\delta_r,
```
using *h*<sub>2</sub>(α) ≤ *h*<sub>2</sub>(δ<sub>*r*</sub>) for α ≤ δ<sub>*r*</sub> ≤ ½, the bound *H*′ for the unaffected part, and α log *B* ≤ δ<sub>*r*</sub> *c*<sup>*r*</sup> log *b* for the affected part. The right-hand side does not depend on *M* and tends to 0 as *r* → ∞ (δ<sub>*r*</sub> → 0, *c*<sup>*r*</sup> → ∞). Hence the limsup and liminf over the number of blocks, and then over *r*, are 0, so dim<sub>FS</sub> = Dim<sub>FS</sub> = 0. ∎

The script checks the carry balance, the identity *D*<sub>*m*</sub> = *a*<sub>*m*</sub> off the carry set and the affected-fraction bound δ<sub>*r*</sub> for every *M* with *c*<sup>*J*−1</sup> < *M* ≤ *c*<sup>*J*</sup> on 87 cases (*b*, *c*, *r*, *J*), including cases with genuine carries beyond the overflow threshold, and it displays the (2, 2), *r* = 1, *M* = 8 counterexample to the naive statement (true blocks 1, 2, 1, 3, 1, 2, 2, 0 against *w*<sub>1</sub> + ν(*m*) = 1, 2, 1, 3, 1, 2, 1, 4).

## 7. The Fermat-reciprocal dual

**Proposition 6 (Paper proof; Finite certificate).** For every *b* ≥ 2, Σ<sub>*n*≥0</sub> 1/(*b*<sup>2<sup>*n*</sup></sup> + 1) = 1/(*b* − 1) − *R*<sub>*b*,2</sub>. For *b* = 2, Σ<sub>*n*≥0</sub> 1/(2<sup>2<sup>*n*</sup></sup> + 1) = 1 − *R*<sub>2,2</sub>, so its binary digits are the complement of those of *R*<sub>2,2</sub>, and every statement of Theorems 4 and 5 transfers with 0 ↔ 1: the ones-frequency is 1 − *p*<sub>1</sub> = 0.46298925356543372528…, and word frequencies are those of the complemented word.

*Proof.* With *N* = *b*<sup>2<sup>*n*</sup></sup>, 1/(*N* − 1) − 1/(*N* + 1) = 2/(*N*<sup>2</sup> − 1), so Σ<sub>*n*=0</sub><sup>*J*</sup> 1/(*b*<sup>2<sup>*n*</sup></sup> + 1) = [1/(*b* − 1) + *R*<sub>*J*</sub>] − 2 *R*<sub>*J*+1</sub> where *R*<sub>*J*</sub> is the partial sum; let *J* → ∞ (the script checks the exact finite identity). For *b* = 2, 1/(*b* − 1) = 1 and 1 − *R* has the complementary digits, since 1 − Σ *d*<sub>*i*</sub>2<sup>−*i*</sup> = Σ(1 − *d*<sub>*i*</sub>)2<sup>−*i*</sup> whenever the expansion of *R* does not end in an infinite run of one digit. By Theorem 3(a) the last digit of *w*<sub>*k*</sub> is *k* mod 2, so both digits occur infinitely often. ∎

The reciprocal Fermat constant is therefore *simply nonnormal with explicit ones-frequency 0.4629892…*, a quantitative sharpening of the nonnormality recorded in `notes/phase18/sources.md` (attributed there to Sude 2026).

## 8. Large bases: the ruler law

**Corollary 7 (Finite certificate; the proof of the *O*(2<sup>−*b*</sup>) rate is Open).** For *c* = 2 and 3 ≤ *b* ≤ 16, the certified digit frequencies satisfy max<sub>*j*</sub> |*p*<sub>*j*</sub>(*b*, 2) − *q*<sub>*j*</sub>| ≤ 4·2<sup>−*b*</sup> for *q*<sub>0</sub> = ½, *q*<sub>*j*</sub> = 2<sup>−(*j*+1)</sup> (1 ≤ *j* ≤ *b* − 1), and the scaled maximum 2<sup>*b*</sup> max<sub>*j*</sub> |*p*<sub>*j*</sub> − *q*<sub>*j*</sub>| increases from 1.1468 (*b* = 3) to 1.249988 (*b* = 16), apparently to 5/4. The mechanism is that ν(*u*) < *b* − 1 except on a set of density 2<sup>−(*b*−1)</sup>, so the base-*b* digit is the ruler value ν(*u*) except near rare carries. In base 2 the carries are not rare, and that is where the counter law enters.

## 9. Falsifications and controls (script)

* Wrong recursions ([*w*][*w* + 2], [*w*][*w* − 1], [*w*][complement of *w*], [*w*][*w*]) all give prefixes different from the true digits.
* The naive ruler heuristic (frequency of binary digit 1 = P[ν<sub>2</sub> odd] = 1/3) misses 0.537… by more than 0.1.
* Tempting rational values 29/54, ½, 15/28, 43/80, 7/13 lie outside the certified interval for *p*<sub>1</sub>(2, 2).
* The counter-law modulus cannot be doubled (fails for *k*<sub>0</sub> ∈ {1, 3, 5}).
* Lemma 2 fails as a digit statement at overflow ((2, 2), *k* = 1, *J* = 3). The same overflow makes the aligned-block law of Theorem 5(d) differ from *w*<sub>*r*</sub> + ν(*m*) for fixed *r* and large *M* ((2, 2), *r* = 1, *M* = 8: true aligned 2-blocks 1, 2, 1, 3, 1, 2, 2, 0 against 1, 2, 1, 3, 1, 2, 1, 4), which is why the proof of 5(d) bounds the carries.
* A run of the digit *b* − 1 does cross a block boundary at (2, 2), *k* = 1 (*w*<sub>2</sub> = 01|10<sub>2</sub>), so the run bound of Theorem 3(d) starts its induction at *k* = 2 for (2, 2).
* The prefix (first 2<sup>13</sup> digits) has ones-frequency 0.53698 ≠ ½ (finite measurement).

## 10. Evidence ledger, scope and escalation hooks

| Item | Label |
|---|---|
| Theorem 1 prefix law; Lemma 2 block identity; Theorem 3 counter law and run bound | **Paper proof**; **Finite certificate** (47 + 136 + 241 exact cases) |
| Theorem 4 (digit series, all-word frequencies with rate) | **Paper proof**; numerical values **Finite certificate** (exact `Fraction` intervals) |
| Theorem 5(a), (b) | **Paper proof** (elementary) |
| Theorem 5(c) value *p*<sub>1</sub>(2, 2) ≠ ½ | **Paper proof** (formula) with **Finite certificate** (exact evaluation and tail bound) |
| Theorem 5(d) Dim<sub>FS</sub> = 0 | **Paper proof** (exact carry balance, uniform in *M*; **Finite certificate** on 87 cases) + **External input** (Bourke–Hitchcock–Vinodchandran 2005) |
| Proposition 6 | **Paper proof** |
| Corollary 7 | **Finite certificate** (rate proof **Open**) |
| Irrationality/transcendence of *p*<sub>1</sub>, disjunctivity, atomlessness and *D*<sub>∞</sub> | **Open** |
| Transcendence of *R*, irrationality of the Fermat constant | **External input** (Golomb, Duverney; not used) |
| Any claim about human peer review | none; cross-provider AI review is not independent human peer review |

No Lean declaration is added; no registry entry, benchmark file, topic map or figure is modified (the two deliverable files are the only changes).

**Wave II/III escalation hooks.**

1. **Lean.** Theorem 1 (the recursion), Lemma 2, Theorem 3(a), 3(d) and the delta recursion are integer identities and run-length facts: a natural `lake build` target (e.g. a module `IncrementDoubling.lean`). The real-analytic step is only ⌊*B*<sub>*k*</sub>*R*⌋ = *w*<sub>*k*</sub>.
2. **Irrationality / transcendence of *p*<sub>1</sub>.** *p*<sub>1</sub> = 1 − ½ Σ ν<sub>2</sub>(*k* + β) 2<sup>−*k*</sup> with a non-integer 2-adic β is a shifted-ruler (Mahler-type) value; is it irrational? Standard Mahler theory does not cover a non-rational shift.
3. **Discrepancy.** Is the limit word measure atomless, so that *D*<sub>∞</sub>(*R*<sub>*b*,*c*</sub>; *b*) exists? An Extremal-Endpoint-style evaluation (GF-279) is the natural tool; unique ergodicity of the orbit closure of the increment-doubling word is the missing ingredient.
4. **Quotients.** What happens to *R*/*d* (or *mR*/*d*)? The Phase 42 residue-head method applies to *R* only through an *a*<sub>*k*</sub>/(*B*<sub>*k*</sub> − 1) periodic part and the ruler tail, so the answer should combine the polygon theorem with the counter law.
5. **Disjunctivity and word spectra.** Is every finite word present, and what is the full word-frequency measure (the 2-block data 01 ≈ 10 suggest a symmetry to test)?
6. **Weights and other exponent sets.** Σ *a*(*n*)/(*b*<sup>*c*<sup>*n*</sup></sup> − 1) for periodic *a*, and exponents *c*<sup>*n*</sup> replaced by a linear recurrence (e.g. Fibonacci exponents, where the ratio is irrational and the block recursion becomes a Fibonacci-type word).
7. **Classification.** Which "increment words" *w* ↦ [*w*]<sup>*c*−1</sup>[σ(*w*)] with σ an automorphism of the odometer arise from Lambert-type constants, and which are Thue–Morse-like (σ = complement)?

**Proposed registry text (not registered; the coordinator assigns the identifier).** *Increment-doubling words and the exact digits of Σ 1/(b<sup>c<sup>n</sup></sup> − 1):* prefix recursion *w*<sub>*k*+1</sub> = Φ<sub>*k*</sub>*w*<sub>*k*</sub> + 1, counter law, existence of all block frequencies with rate *O*<sub>*L*</sub>(log *N*/√*N*), explicit digit-frequency series (for (2, 2): *p*<sub>1</sub> = 0.5370107464345662747…, complement 0.4629892535654337253… for Σ 1/(2<sup>2<sup>n</sup></sup> + 1)), simple nonnormality for every (*b*, *c*), Dim<sub>FS</sub> = 0. Scope: Paper proof with Finite certificates (`scripts/phase43_wildcard_sonnet.py`); External input only for Dim<sub>FS</sub>; irrationality of *p*<sub>1</sub>, *D*<sub>∞</sub> and disjunctivity Open; priority provisional pending human literature review; cross-provider AI review is not independent human peer review.

## Replay

`python -B scripts/phase43_wildcard_sonnet.py` prints the AST audit line, the certification counts above and `PHASE43 W1-W2 SONNET WILDCARD: ALL CHECKS PASSED` (about 9 seconds).
