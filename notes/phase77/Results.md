# Phase 77: kernel-verified results

**Evidence label: Kernel-verified.** The formal results below come from five Lean 4 modules and their [earlier dependencies](../phase76/Results.md), checked against Mathlib with only the axioms `propext`, `Classical.choice` and `Quot.sound`. The proofs on this page are the mathematical content of those modules, written for a reader. A reader who wants the formal text should follow the module links. Cross-model review is not independent human peer review. No benchmark status changes.

| Module | Subject | Section |
|---|---|---|
| [Phase77Tag.lean](../../NormalityChecker/Phase77Tag.lean) | Ternary digits of a sum of two reals: tags, switches, winding | [1](#1-tags-switches-and-winding) |
| [Phase77Score.lean](../../NormalityChecker/Phase77Score.lean) | Histogram scores on six bins, and what a good histogram forces | [2](#2-histogram-scores-and-late-packets) |
| [Phase77Original.lean](../../NormalityChecker/Phase77Original.lean) | Instantiation at the series for log 2, with unproved hypotheses | [3](#3-the-series-for-log-2-conditional-implications) |
| [Phase77Repair.lean](../../NormalityChecker/Phase77Repair.lean) | One thin partition of the series for log 2, repaired for countably many patterns | [4](#4-repairing-a-thin-partition) |
| [Phase77Exchange.lean](../../NormalityChecker/Phase77Exchange.lean) | Exchangeable draws and a full-denominator second moment | [5](#5-exchangeable-draws-and-the-full-denominator-moment) |

**What this page does not claim.** None of these theorems proves that a particular digit occurs infinitely often in the ternary expansion of log 2, or of any other named constant. Sections 1 and 2 are statements about every real number or every finite table. Section 3 shows what would follow from histogram hypotheses on the series for log 2. Those hypotheses are not proved. Whether any trit recurs in log 2 remains open.

## Notation

For a real *t* write ⌊*t*⌋ for the integer part and {*t*} = *t* − ⌊*t*⌋. For a real *z* and an integer *n* ≥ 0 put

```math
\varphi_n(z)=\{3^n z\},\qquad d_{n+1}(z)=\lfloor 3\varphi_n(z)\rfloor,\qquad \beta_n(z)=\lfloor 6\varphi_n(z)\rfloor .
```

So *d*ₙ₊₁(*z*) ∈ {0, 1, 2} is the (*n*+1)st ternary digit of the fractional part of *z*, and the *bin* β*ₙ*(*z*) ∈ {0, …, 5} locates φ*ₙ*(*z*) among six equal intervals. Since 3ⁿ⁺¹*z* = 3⌊3ⁿ*z*⌋ + 3φ*ₙ*(*z*) we have

```math
\varphi_{n+1}(z)=3\varphi_n(z)-d_{n+1}(z).\tag{0}
```

Call *z* **upper at *n*** when φ*ₙ*(*z*) ≥ 1/2, and **lower at *n*** otherwise. A **switch** of *z* at *n* is a change between upper and lower from *n* to *n*+1. It is an **up-switch** if *z* is lower at *n* and upper at *n*+1, and a **down-switch** in the opposite case. A property *P*(*n*) **recurs** if for every *N* there is *n* ≥ *N* with *P*(*n*). A property *P* that does not recur holds only finitely often.

For two reals *s*, *r* the **tag** at *n* is

```math
\tau_n(s,r)=\bigl(\lfloor 6\{3^n s\}\rfloor+\lfloor 6\{3^n r\}\rfloor\bigr)\bmod 6 .
```

A tag is **lower** if it lies in {0, 1} and **upper** if it lies in {3, 4}.

## 1. Tags, switches and winding

Proofs of the finite statements in this section are elementary. The point is that every integer carry is retained. Throughout, *z* = *s* + *r* for arbitrary reals *s*, *r*.

### Theorem 1.1 (six bins)

For all *n*, β*ₙ*(*z*) is τ*ₙ*(*s*, *r*) or τ*ₙ*(*s*, *r*) + 1 reduced mod 6. Consequently:

1. if τ*ₙ* = 2*d* with *d* ∈ {0, 1, 2}, then *d*ₙ₊₁(*z*) = *d*;
2. if τ*ₙ* ∈ {0, 1}, then φ*ₙ*(*z*) < 1/2;
3. if τ*ₙ* ∈ {3, 4}, then φ*ₙ*(*z*) ≥ 1/2.

*Proof.* Put *A* = {3ⁿ*s*}, *B* = {3ⁿ*r*}, *a* = ⌊6*A*⌋, *b* = ⌊6*B*⌋. Then 3ⁿ*z* ≡ *A* + *B* modulo 1, so φ*ₙ*(*z*) = *A* + *B* − *k* with *k* ∈ {0, 1}, because *A* + *B* ∈ [0, 2). Also 6*A* + 6*B* ∈ [*a* + *b*, *a* + *b* + 2), so ⌊6(*A* + *B*)⌋ ∈ {*a* + *b*, *a* + *b* + 1}. Hence β*ₙ*(*z*) = ⌊6(*A* + *B*)⌋ − 6*k* is congruent mod 6 to *a* + *b* or *a* + *b* + 1, and lies in {0, …, 5}. This is the first claim.

For (1), τ = 2*d* ≤ 4 gives β ∈ {2*d*, 2*d* + 1} with no wraparound, so 6φ ∈ [2*d*, 2*d* + 2), that is 3φ ∈ [*d*, *d* + 1). For (2), β ∈ {0, 1, 2} gives 6φ < 3. For (3), β ∈ {3, 4, 5} gives 6φ ≥ 3. ∎

### Theorem 1.2 (switches and orientation)

Let *z* be any real.

1. At an up-switch *n*, φ*ₙ*(*z*) ∈ [1/6, 1/3), *d*ₙ₊₁(*z*) = 0 and β*ₙ*(*z*) = 1.
2. At a down-switch *n*, φ*ₙ*(*z*) ∈ [2/3, 5/6), *d*ₙ₊₁(*z*) = 2 and β*ₙ*(*z*) = 4.
3. For every split *z* = *s* + *r*, the tag at an up-switch is lower and the tag at a down-switch is upper.

*Proof.* Write *p* = φ*ₙ*(*z*) and *d* = *d*ₙ₊₁(*z*), so φₙ₊₁ = 3*p* − *d* by (0). For an up-switch, *p* < 1/2 and 3*p* − *d* ≥ 1/2. If *d* = 1 this says *p* ≥ 1/2, a contradiction. So *d* = 0 (as *p* < 1/2 excludes *d* = 2), whence *p* ≥ 1/6 and *p* < 1/3. Then 6*p* ∈ [1, 2) and β = 1. For a down-switch, *p* ≥ 1/2 and 3*p* − *d* < 1/2. If *d* = 0 then 3*p* < 1/2 is impossible because *p* ≥ 1/2, and if *d* = 1 then *p* < 1/2, a contradiction. So *d* = 2, *p* ≥ 2/3 and 3*p* − 2 < 1/2 gives *p* < 5/6. Then 6*p* ∈ [4, 5) and β = 4.

For (3), Theorem 1.1 gives β ∈ {τ, τ + 1}. If β = 1 then τ ∈ {1, 0}. If β = 4 then τ ∈ {4, 3}. ∎

### Theorem 1.3 (recurrence criteria)

Let *z* be any real.

1. Digit 0 recurs if and only if "lower" recurs.
2. Digit 2 recurs if and only if "φ*ₙ*(*z*) > 1/2" recurs. The strict inequality is necessary.
3. The following are equivalent: switches of *z* recur; both "lower" and "upper" recur; digits 0 and 2 both recur. No irrationality hypothesis is needed.
4. For a split *z* = *s* + *r*: if lower tags recur then digit 0 recurs; if tags equal to 2*d* recur then digit *d* recurs; if lower tags and upper tags both recur (along independent sequences of indices) then switches recur, hence digits 0 and 2 both recur; if upper tags recur and φ*ₙ*(*z*) ≠ 1/2 for all *n* (for instance *z* irrational) then digit 2 recurs.
5. For *z* = 1/2, *z* is upper at every *n* and digit 2 never occurs.

*Proof.* (1) If *d*ₙ₊₁ = 0 then φ*ₙ* < 1/3. Conversely suppose "lower" recurs but *d*ₙ₊₁ ≠ 0 for all *n* ≥ *N*. Take *n* ≥ *N* with φ*ₙ* < 1/2 and put *e*ₖ = 1/2 − φₙ₊ₖ. If *e*ₖ > 0 then φₙ₊ₖ < 1/2 and the digit is not 0, so it is 1, and by (0) φₙ₊ₖ₊₁ = 3φₙ₊ₖ − 1, that is *e*ₖ₊₁ = 3*e*ₖ > 0. Hence *e*ₖ = 3ᵏ*e*₀ for all *k*, contradicting *e*ₖ ≤ 1/2.

(2) If *d*ₙ₊₁ = 2 then φ*ₙ* ≥ 2/3. Conversely suppose φ*ₙ* > 1/2 recurs but the digit is never 2 from *N* on. Take *n* ≥ *N* with φ*ₙ* > 1/2 and put *e*ₖ = φₙ₊ₖ − 1/2. If *e*ₖ > 0 the digit is 1, so φₙ₊ₖ₊₁ = 3φₙ₊ₖ − 1 and *e*ₖ₊₁ = 3*e*ₖ > 0. Again *e*ₖ = 3ᵏ*e*₀ is unbounded, a contradiction. For *z* = 1/2, φ*ₙ* = 1/2 for all *n*, so the digit is always 1; this proves (5) and the necessity of strictness.

(3) Let *u*(*n*) = 1 if *z* is upper at *n* and 0 otherwise. Switches recur if and only if *u* is not eventually constant, that is, both values recur. If *u* is not eventually constant, "lower" recurs, so digit 0 recurs by (1). The last 1 before any later 0 is a down-switch, so down-switches recur, and Theorem 1.2 gives digit 2 at each of them. Conversely digit 0 at *n* gives φ*ₙ* < 1/3, so *u*(*n*) = 0, and digit 2 at *n* gives *u*(*n*) = 1; so *u* takes both values arbitrarily late.

(4) The first two statements follow from Theorem 1.1 and (1). If lower tags and upper tags both recur then *u* takes both values arbitrarily late, and (3) applies. If upper tags recur and φ ≠ 1/2, then φ > 1/2 recurs and (2) applies. ∎

### Theorem 1.4 (counting)

For *N* ≥ 0 let *C*<sub>d</sub>(*z*; *N*) be the number of *n* < *N* with *d*ₙ₊₁(*z*) = *d*, let *U*(*N*) and *D*(*N*) be the numbers of up-switches and down-switches at indices below *N*, and let Sw(*N*) = *U*(*N*) + *D*(*N*). Then

```math
U(N)-D(N)=u(N)-u(0)\in\{-1,0,1\},\qquad U\le C_0,\qquad D\le C_2,
```

```math
\mathrm{Sw}(N)\le 2\min\bigl(C_0(z;N),C_2(z;N)\bigr)+1 .
```

For a split *z* = *s* + *r*, the number of *n* < *N* with τ*ₙ* = 2*d* is at most *C*<sub>d</sub>(*z*; *N*).

*Proof.* The increment *u*(*n*+1) − *u*(*n*) is +1 at an up-switch, −1 at a down-switch and 0 otherwise; summing over *n* < *N* gives the first identity. By Theorem 1.2 each up-switch carries digit 0 and each down-switch digit 2, at distinct indices; this gives the two bounds. Since |*U* − *D*| ≤ 1 we have *U* + *D* ≤ 2 min(*U*, *D*) + 1 ≤ 2 min(*C*₀, *C*₂) + 1. The last claim is Theorem 1.1(1). ∎

A recurring tag gives recurrence only. Theorem 1.4 turns tag counts into digit counts only when the tag counts themselves have positive upper density, and no such statement is made here.

### Theorem 1.5 (half scale)

Let *x* be real and *a*ₙ = ⌊3ⁿ*x*⌋. Then for every *n*:

1. φ*ₙ*(*x*/2) = (*a*ₙ mod 2)/2 + φ*ₙ*(*x*)/2;
2. β*ₙ*(*x*/2) = 3(*a*ₙ mod 2) + *d*ₙ₊₁(*x*);
3. *x*/2 is upper at *n* if and only if *a*ₙ is odd;
4. *x*/2 has a switch at *n* if and only if *d*ₙ₊₁(*x*) = 1;
5. *C*₁(*x*; *N*) = Sw(*x*/2; *N*) ≤ 2 min(*C*₀(*x*/2; *N*), *C*₂(*x*/2; *N*)) + 1;
6. the following are equivalent: digit 1 of *x* recurs; both parities of ⌊3ⁿ*x*⌋ recur; switches of *x*/2 recur; digits 0 and 2 of *x*/2 both recur;
7. for a split *x*/2 = *s*′ + *r*′, a lower tag at *n* forces *a*ₙ even and an upper tag forces *a*ₙ odd, so if lower and upper tags both recur then digit 1 of *x* recurs.

*Proof.* Write *a*ₙ = 2*k* + ε with ε ∈ {0, 1}. Then 3ⁿ*x*/2 = *k* + (ε + φ*ₙ*(*x*))/2 and (ε + φ*ₙ*(*x*))/2 ∈ [0, 1), which is (1). Multiplying by 6 and taking the integer part gives 3ε + ⌊3φ*ₙ*(*x*)⌋, which is (2). For (3): if ε = 0 then φ*ₙ*(*x*/2) < 1/2, and if ε = 1 it is at least 1/2. Next *a*ₙ₊₁ = 3*a*ₙ + *d*ₙ₊₁(*x*), and *a*ₙ₊₁ ≡ *a*ₙ + *d*ₙ₊₁ mod 2, so the parity changes if and only if *d*ₙ₊₁ is odd, that is *d*ₙ₊₁ = 1; with (3) this is (4). Statement (5) is (4) summed over *n* < *N* together with Theorem 1.4 for *x*/2. Statement (6) follows from (3), (4) and Theorem 1.3(3) for *x*/2. Statement (7) follows from Theorem 1.1(2), (3), applied to *x*/2, together with (3) and (6). ∎

The identity *C*₁(2*y*) ≤ 2 min(*C*₀(*y*), *C*₂(*y*)) + 1 (GF-569) is statement (5) with *x* = 2*y*. Statement (5) is not a new count bound. The additions here are the integer carry in (2) and the exact orientation of every switch in Theorem 1.2.

### Theorem 1.6 (winding criterion)

Let cen(*t*) = *t* − ⌊*t* + 1/2⌋ ∈ [−1/2, 1/2), the representative of *t* modulo 1. For a closed index path *c* = (*c*₀, …, *c*ₘ) with *c*ₘ = *c*₀ put

```math
\mathrm{poly}_z(c)=\sum_{i<m}\mathrm{cen}\bigl((3^{c_{i+1}}-3^{c_i})z\bigr).
```

1. poly<sub>z</sub>(*c*) is an integer.
2. If the phases φ<sub>c<sub>i</sub></sub>(*z*) all lie in [0, 1/2), or all lie in [1/2, 1), or more generally lift into one open interval of length 1/2, then poly<sub>z</sub>(*c*) = 0.
3. If *n* is an up-switch and *m* is a down-switch of *z*, then the path (*n*, *m*, *n*+1, *m*+1, *n*) has poly<sub>z</sub> = +1 when φ*ₘ* − φ*ₙ* < 1/2 and −1 otherwise.
4. For every real *z* the following are equivalent: for every *N* there is a closed path with all *c*ᵢ ≥ *N* and poly<sub>z</sub> ≠ 0; switches of *z* recur; digits 0 and 2 of *z* both recur.
5. The same with *z* replaced by *x*/2 is equivalent to recurrence of digit 1 of *x*.

*Proof.* (1) The uncentered sum Σ(3<sup>c<sub>i+1</sub></sup> − 3<sup>c<sub>i</sub></sup>)*z* telescopes to 0 on a closed path, so poly<sub>z</sub> = −Σ⌊(3<sup>c<sub>i+1</sub></sup> − 3<sup>c<sub>i</sub></sup>)*z* + 1/2⌋ is an integer.

(2) Choose lifts *p*ᵢ of the phases with |*p*ᵢ − *p*ⱼ| < 1/2 for all *i*, *j*; this is possible when the phases lie in [0, 1/2), in [1/2, 1), or in one open interval of length 1/2. The difference *p*ᵢ₊₁ − *p*ᵢ lies in (−1/2, 1/2) and is congruent to (3<sup>c<sub>i+1</sub></sup> − 3<sup>c<sub>i</sub></sup>)*z* mod 1, so it equals the centered value. The sum telescopes to *p*ₘ − *p*₀. Both are lifts of the same phase and differ by less than 1, so they are equal and the sum is 0.

(3) Put *p* = φ*ₙ* ∈ [1/6, 1/3) and *q* = φ*ₘ* ∈ [2/3, 5/6). By Theorem 1.2 and (0), φₙ₊₁ = 3*p* ∈ [1/2, 1) and φₘ₊₁ = 3*q* − 2 ∈ [0, 1/2). The four edges are congruent mod 1 to *q* − *p*, 3*p* − *q*, 3(*q* − *p*) − 2 and *p* − 3*q* + 2. Their ranges are (1/3, 2/3), (−1/3, 1/3), (−1, 0) and (−1/3, 1/3). So the second and fourth centered values are the numbers themselves. If *q* − *p* < 1/2 the first is *q* − *p* and the third is 3(*q* − *p*) − 1, and the total is (*q* − *p*) + (3*p* − *q*) + (3*q* − 3*p* − 1) + (*p* − 3*q* + 2) = 1. If *q* − *p* ≥ 1/2 the first is *q* − *p* − 1 and the third is 3(*q* − *p*) − 2, and the total is −1.

(4) If poly<sub>z</sub> ≠ 0 on a path with all *c*ᵢ ≥ *N*, then by (2) the path meets both halves, so "lower" and "upper" both occur at indices ≥ *N*; this holds for every *N*, so Theorem 1.3(3) applies. Conversely, if switches recur, up-switches and down-switches both recur, and (3) gives a path with every index ≥ *N* and poly<sub>z</sub> = ±1. (5) is (4) for *x*/2 together with Theorem 1.5(6). ∎

The winding criterion carries exactly the information of the switch criterion. It is an equivalent reformulation that keeps the rounding integers, not an arithmetic gain.

## 2. Histogram scores and late packets

### Setting

For a probability vector *H* on ℤ/6 define the **score**

```math
D(H)=6\sum_{w}\bigl(H_w-\tfrac16\bigr)^2 .
```

This is a finite histogram score, not an interval discrepancy. For a finite set *P* ⊂ ℕ of starts and reals *s*, *r*, let *b*<sub>w</sub>(*P*) be the number of *n* ∈ *P* with τ*ₙ*(*s*, *r*) = *w*, put *B* = |*P*| = Σ*b*<sub>w</sub> and *Q*<sub>w</sub> = *b*<sub>w</sub>/*B*.

### Proposition 2.1 (scores and integer thresholds)

1. If Σ*H*<sub>w</sub> = 1 then *D*(*H*) = 6Σ*H*<sub>w</sub>² − 1, and *D*(*H*) ≥ 6/|*S*| − 1 whenever *H* is supported on a nonempty set *S*.
2. For *B* > 0: *D*(*Q*) < 1/5 if and only if 5Σ*b*<sub>w</sub>² < *B*², and *D*(*Q*) < 1/2 if and only if 4Σ*b*<sub>w</sub>² < *B*².
3. If 5Σ*b*<sub>w</sub>² < *B*² then every *b*<sub>w</sub> > 0. If 4Σ*b*<sub>w</sub>² < *B*² then for all *i* ≠ *j* we have *b*ᵢ > 0 or *b*ⱼ > 0; in particular *b*₀ + *b*₁ > 0 and *b*₃ + *b*₄ > 0.
4. With *U* = *b*₀ + *b*₁ and *V* = *b*₃ + *b*₄: |*U* − *V*| < *B* − *b*₂ − *b*₅ if and only if *U* > 0 and *V* > 0.
5. Both thresholds are sharp. For *b* = (*m*, *m*, 0, *m*, *m*, *m*) one has 5Σ*b*² = *B*², bin 2 is empty and *D* = 1/5. For *b* = (*m*, *m*, *m*, 0, 0, *m*) one has 4Σ*b*² = *B*², *b*₃ + *b*₄ = 0 and *D* = 1/2.

*Proof.* (1) 6Σ(*H* − 1/6)² = 6Σ*H*² − 2Σ*H* + 1 = 6Σ*H*² − 1. By Cauchy–Schwarz 1 = (Σ<sub>S</sub> *H*)² ≤ |*S*| Σ*H*², so *D* ≥ 6/|*S*| − 1. (2) With *H* = *Q*: *D* < 1/5 means 6Σ*b*²/*B*² < 6/5, and *D* < 1/2 means 6Σ*b*²/*B*² < 3/2. (3) If some *b*<sub>w</sub> = 0, the support has at most 5 elements, so *D*(*Q*) ≥ 6/5 − 1 = 1/5; if two entries *b*ᵢ, *b*ⱼ with *i* ≠ *j* vanish, the support has at most 4 elements and *D*(*Q*) ≥ 6/4 − 1 = 1/2. Apply (2). (4) *B* − *b*₂ − *b*₅ = *U* + *V*, and |*U* − *V*| < *U* + *V* exactly when min(*U*, *V*) > 0, for *U*, *V* ≥ 0. (5) Direct: Σ*b*² = 5*m*² with *B* = 5*m*, and Σ*b*² = 4*m*² with *B* = 4*m*. ∎

### Proposition 2.2 (margins)

Let Σ*H*<sub>w</sub> = 1 and *D*(*H*) ≤ *c*. Then *H*<sub>w</sub> ≥ (1 − √(5*c*))/6 for every *w*. For counts, *b*<sub>w</sub> ≥ *B*(1 − √(5*c*))/6 whenever *D*(*Q*) ≤ *c*. The margin is sharp: for 0 ≤ *c* ≤ 1/5 and every *w*₀ there is a nonnegative unit-mass *H* with *D*(*H*) = *c* and *H*<sub>w₀</sub> = (1 − √(5*c*))/6.

*Proof.* Fix *w*. By Cauchy–Schwarz over the other five bins, Σ<sub>v≠w</sub>(*H*<sub>v</sub> − 1/6)² ≥ (1/5)(Σ<sub>v≠w</sub>(*H*<sub>v</sub> − 1/6))² = (1/5)(*H*<sub>w</sub> − 1/6)². Hence *D*(*H*)/6 ≥ (6/5)(*H*<sub>w</sub> − 1/6)², that is (*H*<sub>w</sub> − 1/6)² ≤ 5*c*/36 and *H*<sub>w</sub> ≥ (1 − √(5*c*))/6. For sharpness put δ = √(5*c*)/6, *H*<sub>w₀</sub> = 1/6 − δ and *H*<sub>v</sub> = 1/6 + δ/5 for the other five *v*. These sum to 1, are nonnegative because *c* ≤ 1/5, and *D* = 6(δ² + 5(δ/5)²) = 36δ²/5 = *c*. ∎

### Proposition 2.3 (Fourier form)

If Σ*H*<sub>w</sub> = 1 then *D*(*H*) = 2|*A*₁|² + 2|*A*₂|² + *A*₃², where *A*ₕ = Σ<sub>w</sub> *H*<sub>w</sub> ω<sup>−hw</sup> with ω = exp(2π*i*/6). In real coordinates

```math
|A_1|^2=\Bigl(H_0+\tfrac{H_1-H_2-H_4+H_5}{2}-H_3\Bigr)^2+\tfrac34\,(H_1+H_2-H_4-H_5)^2,
```

```math
|A_2|^2=\Bigl(H_0+H_3-\tfrac{H_1+H_2+H_4+H_5}{2}\Bigr)^2+\tfrac34\,(H_1-H_2+H_4-H_5)^2,
```

and *A*₃ = *H*₀ − *H*₁ + *H*₂ − *H*₃ + *H*₄ − *H*₅.

*Proof.* Parseval on ℤ/6 gives 6Σ*H*<sub>w</sub>² = Σₕ|*A*ₕ|². Here *A*₀ = 1 and *A*₆₋ₕ is the conjugate of *A*ₕ, so 6Σ*H*² = 1 + 2|*A*₁|² + 2|*A*₂|² + *A*₃². Subtract 1 and use Proposition 2.1(1). The real coordinates come from ω<sup>−w</sup> = 1, 1/2 − *i*√3/2, −1/2 − *i*√3/2, −1, −1/2 + *i*√3/2, 1/2 + *i*√3/2 and the same list for ω<sup>−2w</sup>. ∎

### Theorem 2.4 (late packets for an actual sum)

Let *s*, *r* be reals and *z* = *s* + *r*. Let *P* be a finite nonempty set of starts.

1. If 5Σ*b*<sub>w</sub>(*P*)² < |*P*|², then every digit 0, 1, 2 of *z* occurs at some *n* ∈ *P*. If 4Σ*b*<sub>w</sub>(*P*)² < |*P*|², then *z* is lower at some *n* ∈ *P* and upper at some *n*′ ∈ *P*.
2. If *D*(*Q*(*P*)) ≤ *c* ≤ 1/5, then each digit *d* ∈ {0, 1, 2} of *z* occurs at least |*P*|(1 − √(5*c*))/6 times among the starts in *P*.
3. (Recurrence.) If for every *N* there is a packet *P* of starts all ≥ *N* with 5Σ*b*² < |*P*|², then each digit 0, 1, 2 of *z* recurs. If the packet satisfies 4Σ*b*² < |*P*|², then "lower" and "upper" both recur, and by Theorem 1.3(3) switches of *z* recur and digits 0 and 2 both recur.
4. (Upper density.) Fix δ > 0 and *c* ≤ 1/5. If for every *N* there are *X* ≥ *N* and *P* ⊆ [0, *X*) with |*P*| ≥ δ*X* and *D*(*Q*(*P*)) ≤ *c*, then for each digit *d* ∈ {0, 1, 2} there are arbitrarily large *Y* with #{*n* < *Y* : *d*ₙ₊₁(*z*) = *d*} ≥ δ(1 − √(5*c*))/6 · *Y*.

*Proof.* (1) By Proposition 2.1(3), *b*₀, *b*₂, *b*₄ > 0 under the first hypothesis, so tags 0, 2, 4 each occur in *P*, and Theorem 1.1(1) gives digits 0, 1, 2. Under the second hypothesis *b*₀ + *b*₁ > 0 and *b*₃ + *b*₄ > 0, so a lower tag and an upper tag occur, and Theorem 1.1(2), (3) apply. (2) By Proposition 2.2, the count of tag 2*d* is at least |*P*|(1 − √(5*c*))/6, and each such start carries digit *d*. (3) is (1) with *P* ⊂ [*N*, ∞). (4) The count over *n* < *X* is at least the count over *P*, which is at least |*P*|(1 − √(5*c*))/6 ≥ δ*X*(1 − √(5*c*))/6, and *Y* = *X*. ∎

The packet hypotheses of Theorem 2.4 are hypotheses about the actual tag histogram of the pair (*s*, *r*). No estimate of such a histogram for the series of log 2 is proved here.

### Proposition 2.5 (the nine-slot pool)

Let the slot set be Σ = {0, 1, 2, 5, 6, 7, 10, 11, 12}. For positive integers *M*, *L*, *A* with *A* ≤ *L* put pool(*M*, *L*, *A*) = {*M* + *a* + *jL* : 0 ≤ *a* < *A*, *j* ∈ Σ}. Then |pool| = 9*A*. For *k* ≥ 3 let *e* = 5<sup>k−2</sup> and poolK(*k*) = pool(25*e*, 4*e*, 2*e* − 2). Then:

1. poolK(*k*) ⊆ [5ᵏ, 77*e*) and |poolK(*k*)| = 18*e* − 18;
2. 77*e* ≤ 6 |poolK(*k*)|, so poolK(*k*) fills at least one sixth of [0, 77*e*).

*Proof.* Each element *a* + *jL* with 0 ≤ *a* < *A* ≤ *L* determines *j* = ⌊(*a* + *jL*)/*L*⌋ and then *a*, so the 9*A* elements are distinct. Here *M* = 25*e* = 5ᵏ, *L* = 4*e*, *A* = 2*e* − 2 ≤ *L*, the least element is 25*e*, and the greatest is 25*e* + (2*e* − 3) + 12 · 4*e* = 75*e* − 3 < 77*e*. Finally 6 · 9(2*e* − 2) = 108*e* − 108 ≥ 77*e* because 31*e* ≥ 155 > 108 for *e* ≥ 5. ∎

### Theorem 2.6 (pooled-start criteria)

Let *s*, *r* be reals and *z* = *s* + *r*.

1. If for unboundedly many *k* ≥ 3 the pool poolK(*k*) satisfies 5Σ*b*<sub>w</sub>² < |poolK(*k*)|², then every digit 0, 1, 2 of *z* recurs.
2. If for unboundedly many *k* ≥ 3 it satisfies 4Σ*b*<sub>w</sub>² < |poolK(*k*)|², then switches of *z* recur and digits 0 and 2 recur.
3. If for unboundedly many *k* ≥ 3 it satisfies *D*(*Q*) ≤ *c* ≤ 1/5, then each digit of *z* has upper density at least (1 − √(5*c*))/36.

*Proof.* The starts of poolK(*k*) are at least 5ᵏ, which tends to infinity, so Theorem 2.4(3) applies for (1) and (2). For (3) use Theorem 2.4(4) with *X* = 77*e* ≥ 5ᵏ ≥ *N*, δ = 1/6 from Proposition 2.5, which gives (1 − √(5*c*))/36. ∎

### Proposition 2.7 (compression of a conditional table)

Work with tables *N*(*u*, *v*) of nonnegative integers on (ℤ/6)². Let colSum<sub>v</sub> = Σ<sub>u</sub> *N*(*u*, *v*), cond(*u*, *v*) = *N*(*u*, *v*)/colSum<sub>v</sub> (equal to 0 for an empty column), *b*<sub>w</sub> = Σ<sub>v</sub> *N*(*w* − *v*, *v*), and *q*<sub>w</sub> = (1/6)Σ<sub>v</sub> cond(*w* − *v*, *v*). The array *N*(*u*, *v*) is the table of bins of ⌊3ⁿ*s*⌋ and ⌊3ⁿ*r*⌋ over *n* ∈ *P*, and *b*<sub>w</sub> is exactly the raw tag histogram.

1. (Variance identity.) For any real 6 × 6 array δ with diagonal means *m*<sub>w</sub>(δ) = (1/6)Σ<sub>v</sub> δ(*w* − *v*, *v*),

```math
\sum_{u,v}\delta(u,v)^2=6\sum_w m_w(\delta)^2+\sum_w\sum_v\bigl(\delta(w-v,v)-m_w(\delta)\bigr)^2 .
```

2. (Projection inequality.) For any two arrays cond, cond′: 6Σ<sub>w</sub>(*q*<sub>w</sub> − *q*′<sub>w</sub>)² ≤ Σ<sub>u,v</sub>(cond − cond′)².
3. *q*<sub>w</sub> > 0 if and only if *b*<sub>w</sub> > 0. If every column sum is at least *m* then *b*<sub>w</sub> ≥ 6*m* *q*<sub>w</sub>. If every column is nonempty then Σ<sub>w</sub> *q*<sub>w</sub> = 1.
4. (Transfer.) Let *N*′ be a second table with the same rows and starts, with *D*(*q*′) ≤ ε and Σ(cond − cond′)² ≤ η. Then √*D*(*q*) ≤ √η + √ε. If in addition every column of *N* is nonempty and (√η + √ε)² < 1/5, then every *b*<sub>w</sub> > 0, so every digit 0, 1, 2 occurs among the starts. If every column sum is at least *m*, then *b*<sub>w</sub> ≥ *m*(1 − √5(√η + √ε)).
5. (The projection inequality fails for raw histograms.) Let *N*¹(*u*, *v*) = 1 for *u* = 0 and 0 otherwise, and *N*²(0, 0) = 2, *N*²(0, *v*) = 1 for *v* ≠ 0 and *N*²(*u*, *v*) = 0 for *u* ≠ 0. Their conditional tables are equal, but their raw histograms are *b*¹ = (1, 1, 1, 1, 1, 1) and *b*² = (2, 1, 1, 1, 1, 1), so the normalized raw histograms differ.
6. (Uniform marginals with poor conditionals.) Let *N*(*u*, *v*) = 1 if (*u* − *v*) mod 6 ≤ 3 and 0 otherwise. Then *q*<sub>w</sub> = 1/6 and the normalized raw histogram is uniform, yet 6Σ<sub>u</sub>(cond(*u*, *v*) − 1/6)² = 1/2 in every column *v*.

*Proof.* (1) The 36 cells split into the six diagonals {(*w* − *v*, *v*) : *v*} of six cells. On one diagonal Σδ² = 6*m*² + Σ(δ − *m*)² because Σ(δ − *m*) = 0. Sum over *w*. (2) Apply (1) to δ = cond − cond′ and drop the within-diagonal term. (3) cond(*u*, *v*) > 0 if and only if *N*(*u*, *v*) > 0, so *q*<sub>w</sub> > 0 if and only if some *N*(*w* − *v*, *v*) > 0, that is *b*<sub>w</sub> > 0. Also *b*<sub>w</sub> = Σ<sub>v</sub> cond(*w* − *v*, *v*) · colSum<sub>v</sub> ≥ *m* Σ<sub>v</sub> cond(*w* − *v*, *v*) = 6*m* *q*<sub>w</sub>. If all columns are nonempty, each column of cond sums to 1, so Σ<sub>w</sub> *q*<sub>w</sub> = (1/6) · 6 = 1. (4) The score is the squared Euclidean distance from the uniform vector, scaled by 6, so Minkowski gives √*D*(*q*) ≤ √(6Σ(*q* − *q*′)²) + √*D*(*q*′) ≤ √η + √ε by (2). With Σ*q* = 1 and *D*(*q*) ≤ *c* := (√η + √ε)² < 1/5, Proposition 2.2 gives *q*<sub>w</sub> ≥ (1 − √(5*c*))/6 > 0; use (3), and √(5*c*) = √5(√η + √ε). Positivity of *b*₀, *b*₂, *b*₄ gives all three digits by Theorem 1.1(1). (5) Each column of *N*¹ sums to 1, and of *N*² to 2 in column 0 and to 1 otherwise, with the same normalized entries. The raw diagonals are *b*¹<sub>w</sub> = #{*v* : *w* − *v* = 0} = 1 and *b*²<sub>w</sub> = *N*²(0, *w*), which is 2 for *w* = 0 and 1 otherwise. (6) Each column contains four ones, so cond = 1/4 on four cells and 0 on two. Then *q*<sub>w</sub> = (1/6)·(1/4)·#{*v* : (*w* − 2*v*) mod 6 ≤ 3} = 4/24, because the residues *w* − 2*v* run twice over three values of one parity, two of which are ≤ 3. The raw histogram has *b*<sub>w</sub> = 4 for every *w*. In a column 6(4(1/4 − 1/6)² + 2(1/6)²) = 6(1/36 + 1/18) = 1/2. ∎

Items (5) and (6) show that a score for the raw histogram and a score for the conditional table are genuinely different quantities, and that uniformity of one does not give information about the other. Item (4) is conditional on the two stated hypotheses; this module proves no estimate of ε or η for any actual deletion.

## 3. The series for log 2: conditional implications

Let *a*<sub>m</sub> = 2/(*m* 3<sup>m</sup>) for odd *m* ≥ 1. Since log 2 = 2 artanh(1/3), Σ<sub>m odd</sub> *a*<sub>m</sub> = log 2. For a set *D* of odd positive integers write σ(*D*) = Σ<sub>m∈*D*</sub> *a*<sub>m</sub>. Let the ray be *R* = {3<sup>i</sup> 5<sup>j</sup> : *i*, *j* ≥ 0} (all odd), and put *first* = σ(*R*) and *rest* = σ(odd ∖ *R*).

**Proposition 3.1.** *first* + *rest* = log 2. This is the instance *D* = *R* of the identity σ(*D*) + σ(odd ∖ *D*) = log 2, which is a rearrangement of an absolutely convergent series.

For reals *s*, *r* and a **price** *p* ∈ ℕ, say that (*s*, *r*) **passes at price *p*** if for every *K* there is *k* ≥ max(*K*, 3) with *p* Σ<sub>w</sub> *b*<sub>w</sub>(poolK(*k*))² < |poolK(*k*)|², where *b*<sub>w</sub> counts the tags of (*s*, *r*) on poolK(*k*).

### Theorem 3.2 (conditional implications, kernel-verified)

1. If (*s*, *r*) passes at price 4 then switches of *s* + *r* recur, and digits 0 and 2 of *s* + *r* both recur.
2. If (*s*, *r*) passes at price 5 then every digit of *s* + *r* recurs.
3. If (*first*, *rest*) passes at price 4 then digits 0 and 2 of log 2 recur in base 3.
4. If (*first*/2, *rest*/2) passes at price 4 then digit 1 of log 2 recurs in base 3.
5. If (*first*, *rest*) passes at price 5 then every digit 0, 1, 2 of log 2 recurs in base 3.

*Proof.* Items (1) and (2) are Theorem 2.6(2) and 2.6(1). Item (3) applies (1) with *s* = *first*, *r* = *rest* and Proposition 3.1. For (4), (1) gives that switches of (*first* + *rest*)/2 = (log 2)/2 recur, and Theorem 1.5(6) with *x* = log 2 converts these to recurrence of digit 1 of *x*. Item (5) applies (2) with *s* = *first*, *r* = *rest*. ∎

**Scope.** These are implications. No hypothesis of the form "(*first*, *rest*) passes at price 4 or 5" is proved or refuted here, and whether any digit of log 2 recurs in base 3 is open. The hypotheses are not vacuous in general. For example (*s*, *r*) = (0, *r*) passes at price 5 whenever *r* is normal in base 3. Normality gives equidistribution of {3ⁿ*r*}, and each of the nine windows of poolK(*k*) has length proportional to its start, so each of the six bins receives asymptotically one sixth of the starts, and then 5Σ*b*² ≈ (5/6)|poolK|² < |poolK|². This remark is an elementary side comment, not a Lean statement.

### Lemma 3.3 (a summability lemma for integrated costs)

Let *P*ₙ, *Q*ₙ, *e*ₙ be real sequences with *P*ₙ ≥ 0, *Q*ₙ ≥ 0 and Σ|*e*ₙ| < ∞. If *Q*ₙ + *P*ₙ₊₁ ≤ *P*ₙ + *e*ₙ for all *n*, then Σ*Q*ₙ converges.

*Proof.* By induction Σ<sub>i&lt;n</sub>*Q*ᵢ + *P*ₙ ≤ *P*₀ + Σ<sub>i&lt;n</sub>*e*ᵢ. Since *P*ₙ ≥ 0, the partial sums of the nonnegative series Σ*Q*ₙ are bounded by *P*₀ + Σ|*e*ᵢ|, so it converges. ∎

## 4. Repairing a thin partition

The [column bound](../../NormalityChecker/Phase76Partition.lean) and [simultaneous selection](../../NormalityChecker/Phase76Union.lean) supply the sparse cores.

### Setting

Use *a*<sub>m</sub> and σ as in Section 3 and write Odd for the positive odd integers. A **partition** is a family (*D*<sub>l</sub>)<sub>l∈ℕ</sub> of infinite, pairwise disjoint sets of odd integers whose union is Odd. For a set *D* and real *x* let count(*D*, *x*) = #{*m* ∈ *D* : 1 ≤ *m* ≤ ⌊*x*⌋}. Let tower(0) = 1, tower(*s* + 1) = 2<sup>tower(*s*)</sup>, and logstar(*x*) = min{*j* : *x* ≤ tower(*j*)}. A class is **thin** if count(*D*<sub>l</sub>, *x*) ≤ max(1, logstar(*x*)) for all *x* ≥ 1. A real number is **normal in base *b*** if every word of every length *k* occurs among the overlapping blocks of its fractional digits with limiting frequency *b*<sup>−k</sup>. A sequence of integers is **bounded** if its absolute values are bounded.

### Input from the thin-partition construction

This section uses the following kernel-verified facts about the columns of the Phase 76 thin-partition construction. They are the only inputs.

**(T)** For every countable family *Y* : ℕ → ℝ of translations there are sets *col*<sub>l</sub> ⊆ Odd (*l* ∈ ℕ) such that:

1. the columns are infinite and pairwise disjoint;
2. every element of *col*<sub>l</sub> is a mark of some stage *s* ≥ *l*, and a mark of stage *s* exceeds tower(*s* + 1); consequently, if *m* ∈ *col*<sub>l</sub> with *m* ≤ *x*, then *l* < logstar(*x*);
3. count(*col*<sub>l</sub>, *x*) ≤ logstar(*x*) − 1 for all *l* and *x* ≥ 1 (truncated at 0);
4. for every bounded *d* : ℕ → ℤ with *d*<sub>l</sub> ≠ 0 for some *l*, every *n*, and every base *b* ≥ 3 with 3 | *b*, the number *Y*ₙ + Σ<sub>l</sub> *d*<sub>l</sub> σ(*col*<sub>l</sub>) is normal in base *b*.

(Item 2: the proof of (3) in the construction uses the same separation.)

### Theorem 4.1 (single repair)

Let *X* : ℕ → ℝ be any countable list of translations, let *R* ⊆ ℕ be any infinite set of labels, and let (*C*ₙ)ₙ be any countable list of bounded integer patterns *C*ₙ : ℕ → ℤ. There are a partition (*D*<sub>l</sub>), sets *core*<sub>l</sub> ⊆ *D*<sub>l</sub> and a set *J* ⊆ *R* of labels such that:

1. every σ(*D*<sub>l</sub>) > 0 and Σ<sub>l</sub> σ(*D*<sub>l</sub>) = log 2;
2. every class is thin, and count(*core*<sub>l</sub>, *x*) ≤ logstar(*x*) − 1;
3. *D*<sub>l</sub> ∖ *core*<sub>l</sub> has at most one element, and *D*<sub>l</sub> = *core*<sub>l</sub> for *l* ∉ *J*;
4. *J* is infinite and every *C*ₙ is eventually constant on *J*;
5. for every bounded *c* with *c*<sub>l</sub> = *a* for all *l* ∈ *J* beyond some *N*, the series Σ*c*<sub>l</sub> σ(*D*<sub>l</sub>) converges and

```math
\sum_l c_l\,\sigma(D_l)=a\log 2+\sum_l (c_l-a)\,\sigma(core_l)+q\qquad\text{for some }q\in\mathbb{Q};
```

6. for every bounded *d* with some *d*<sub>l</sub> ≠ 0, every *i*, every *z* ∈ ℤ, every *q* ∈ ℚ and every base *b* ≥ 3 with 3 | *b*, the number *X*ᵢ + *z* log 2 + *q* + Σ<sub>l</sub> *d*<sub>l</sub> σ(*core*<sub>l</sub>) is normal in base *b*;
7. for every bounded *c* that is eventually constant on *J* and not constant, every *i*, every *q* ∈ ℚ and every such base *b*, the number *X*ᵢ + *q* + Σ<sub>l</sub> *c*<sub>l</sub> σ(*D*<sub>l</sub>) is normal in base *b*.

*Proof.* **Cores.** Enumerate the countable family {*X*ᵢ + *z* log 2 + *q* : *i* ∈ ℕ, *z* ∈ ℤ, *q* ∈ ℚ} as *Y*, and let *col*<sub>l</sub> be the columns given by (T). Put *core*<sub>l</sub> = *col*<sub>l</sub>. Then (6) is (T)(4) applied to the entry of *Y* with the required indices.

**Choice of *J*.** Put *T*₀ = *R*. Given an infinite *T*ₙ, the bounded pattern *C*ₙ takes finitely many values on it, so some value *a*ₙ is taken on an infinite subset *T*ₙ₊₁ ⊆ *T*ₙ. Choose *j*(0) < *j*(1) < … with *j*(*n*) ∈ *T*ₙ₊₁ and let *J* = {*j*(*n*)}. Then *J* ⊆ *R* is infinite. For *m* ≥ *n*, *j*(*m*) ∈ *T*ₘ₊₁ ⊆ *T*ₙ₊₁, so *C*ₙ(*j*(*m*)) = *a*ₙ; every label of *J* at or above *j*(*n*) is some *j*(*m*) with *m* ≥ *n*. This is (4). Note that *J* does not depend on the columns.

**The residual.** Put *Res* = Odd ∖ ⋃<sub>l</sub> *col*<sub>l</sub>. This set is infinite. By (T)(2), an element of the union that is at most *x* lies in a column *l* < logstar(*x*), and each such column contributes at most logstar(*x*) elements below *x* by (T)(3), so the union has at most logstar(*x*)² elements at most *x*. Since logstar grows slower than any power, while there are about *x*/2 odd integers at most *x*, the residual is infinite. Let *rep*(0) < *rep*(1) < … be its increasing enumeration.

**The classes.** Put *D*<sub>l</sub> = *col*<sub>l</sub> ∪ {*rep*(*n*) : *j*(*n*) = *l*}. Since *j* is injective, each label receives at most one residual element, none if *l* ∉ *J*, and the elements *rep*(*n*) are distinct and disjoint from the columns. So the *D*<sub>l</sub> are pairwise disjoint, infinite, and their union is the union of the columns and *Res*, which is Odd. This is a partition, and (3) holds with *core* = *col*. Each σ(*D*<sub>l</sub>) ≥ σ(*col*<sub>l</sub>) > 0, and Σ<sub>l</sub> σ(*D*<sub>l</sub>) = σ(Odd) = log 2 because the *D*<sub>l</sub> partition Odd and all terms are positive. This is (1). For (2), count(*D*<sub>l</sub>, *x*) ≤ count(*col*<sub>l</sub>, *x*) + 1 ≤ (logstar(*x*) − 1) + 1 when logstar(*x*) ≥ 1, and ≤ 0 + 1 when logstar(*x*) = 0; in both cases this is at most max(1, logstar(*x*)).

**The identity (5).** A bounded *c* has Σ|*c*<sub>l</sub>| σ(*D*<sub>l</sub>) < ∞, so the series converges. Let *c*<sub>l</sub> = *a* for *l* ∈ *J*, *l* ≥ *N*, and let *N*′ be the number of *n* with *j*(*n*) < *N*. Then *c*(*j*(*n*)) = *a* for *n* ≥ *N*′. Since *D*<sub>l</sub> ∖ *core*<sub>l</sub> = {*rep*(*n*)} if *l* = *j*(*n*) and is empty otherwise,

```math
\sum_l c_l\sigma(D_l)=\sum_l c_l\sigma(core_l)+\sum_{n} c(j(n))\,a_{rep(n)} .
```

Split the second sum at *N*′: it equals Σ<sub>n&lt;N′</sub>(*c*(*j*(*n*)) − *a*) *a*<sub>rep(n)</sub> + *a* Σ<sub>n</sub> *a*<sub>rep(n)</sub>. The last series is σ(*Res*) = log 2 − Σ<sub>l</sub> σ(*core*<sub>l</sub>). Substituting,

```math
\sum_l c_l\sigma(D_l)=a\log 2+\sum_l (c_l-a)\sigma(core_l)+q,\qquad q=\sum_{n<N'}\bigl(c(j(n))-a\bigr)\frac{2}{rep(n)\,3^{rep(n)}} .
```

The number *q* is a finite sum of rationals.

**Actual normality (7).** Let *c* be bounded, eventually constant on *J* with value *a*, and not constant. Put *d* = *c* − *a*, which is bounded and not identically zero. By (5) and the choice of *q*, with *q*₀ the rational of (5),

```math
X_i+q+\sum_l c_l\sigma(D_l)=X_i+a\log 2+(q+q_0)+\sum_l d_l\sigma(core_l),
```

which is normal in the required bases by (6) with *z* = *a* and rational *q* + *q*₀. The rational *q*₀ depends on the columns, on *j* and on *c*; that is allowed in (6), because (6) quantifies over all rationals and all integers *z*. ∎

**The extra unit is necessary.** In the partition above some class *D*<sub>l</sub> has count(*D*<sub>l</sub>, 1) = 1 while logstar(1) = 0. Indeed 1 is an odd integer and, by (T)(2), no column contains 1 because marks exceed tower(1) = 2. So 1 is the least element of *Res*, equal to *rep*(0), and it lies in the class labelled *j*(0). The bound count(*D*<sub>l</sub>, *x*) ≤ logstar(*x*) therefore fails at *x* = 1, and the term max(1, ·) is needed.

**Relation to earlier statements.** A nonzero form Σ<sub>l∈*s*</sub> *c*<sub>l</sub> σ(*D*<sub>l</sub>) with *s* finite is a bounded pattern that vanishes on *J* beyond some label, so item (7) covers it, with every class thin. The earlier all-pattern statement for the same series keeps one residual class that is not thin. The two statements are alternatives: Theorem 4.1 asserts normality only for patterns eventually constant on *J*. For a bounded pattern that is not eventually constant on *J* the repair error Σ<sub>n</sub>(*c*(*j*(*n*)) − *a*) *a*<sub>rep(n)</sub> is an infinite series not shown to be rational or to lie in the countable family *Y*, and no conclusion is drawn.

### Corollary 4.2 (lists and unions)

Let *X*, (*C*ₙ) and a list (*S*ₙ) of sets of labels be given. There are a partition (*D*<sub>l</sub>) of Odd into thin classes with Σσ(*D*<sub>l</sub>) = log 2 and an infinite set *J* of even labels such that:

1. for every *n* and every nonconstant *C*ₙ, every *q* ∈ ℚ, *i* and admissible base *b*, *X*ᵢ + *q* + Σ *C*ₙ(*l*) σ(*D*<sub>l</sub>) is normal in base *b*;
2. σ(⋃<sub>i∈*S*ₙ</sub> *D*<sub>i</sub>) is normal in every base *b* ≥ 3 with 3 | *b*, whenever *S*ₙ is nonempty and not all of ℕ;
3. σ(⋃<sub>i∈*T*</sub> *D*<sub>i</sub>) is normal in such bases for every nonempty proper set *T* of labels such that *J* ∩ *T* is finite or *J* ∖ *T* is finite;
4. σ(⋃<sub>i∈*T*</sub> *D*<sub>i</sub>) is normal in such bases for every nonempty set *T* of odd labels.

*Proof.* Take *R* = the even labels in Theorem 4.1, add the translation 0 to *X*, and add the indicators 1<sub>S<sub>n</sub></sub> to the list of patterns (the interleaved list is again countable). A union over a set *T* equals the series with *c* = 1<sub>T</sub>, whose value is σ(⋃<sub>i∈*T*</sub>*D*<sub>i</sub>). For (1) and (2), the pattern is in the list, hence eventually constant on *J*, and it is nonconstant when *T* is nonempty and proper. For (3), 1<sub>T</sub> is eventually 0 or eventually 1 on *J*. For (4), 1<sub>T</sub> vanishes on *J* because *J* consists of even labels, and it is nonconstant because it takes value 1 on *T* and value 0 at the even label 0. Apply Theorem 4.1(7) with *q* = 0 and the translation 0. ∎

### Corollary 4.3 (computable patterns and unions; existence only)

For every translation list *X* there is one partition (*D*<sub>l</sub>) of Odd into thin classes with Σσ(*D*<sub>l</sub>) = log 2 such that:

1. for every computable bounded nonconstant *c* : ℕ → ℤ, every rational *q*, every *i* and every base *b* ≥ 3 with 3 | *b*, *X*ᵢ + *q* + Σ<sub>l</sub> *c*<sub>l</sub> σ(*D*<sub>l</sub>) is normal in base *b*;
2. σ(⋃<sub>i∈*S*</sub> *D*<sub>i</sub>) is normal in every such base for every computable, nonempty, proper set *S* of labels;
3. the same holds for every nonempty set of odd labels, and these sets form an uncountable family.

*Proof.* There are countably many computable functions ℕ → ℤ, since each has a program code, and countably many computable sets, since each has a computable indicator. Apply Corollary 4.2 with the list of all computable bounded patterns and all computable indicators. For the uncountability in (3), the map *S* ↦ {1} ∪ {2*s* + 3 : *s* ∈ *S*} sends subsets of ℕ injectively to nonempty sets of odd labels, and the power set of ℕ is uncountable. ∎

**What is not claimed.** The partition of Theorems 4.1 and Corollaries 4.2 and 4.3 is obtained by classical existence arguments: the choice of an infinite fibre, the choice of the columns in (T), and the enumeration of the residual are not effective. The partition itself is not claimed to be computable. The label set *J* is chosen before the translations are exposed to the construction of the columns, and the quantifier order matters: *C*ₙ must be eventually constant on *J*. No rate is given.

## 5. Exchangeable draws and the full-denominator moment

For the earlier frequency range see [the pool argument](../../NormalityChecker/Phase76Pool.lean).

### Part A. Exchangeable draws

Let ι be a finite set of labels with *r* = |ι|, β a finite menu, α a finite alphabet and col : β → α a colouring. A **draw** is a function ω : ι → β. A weight μ ≥ 0 on draws is **exchangeable** if μ(ω∘*g*) = μ(ω) for every permutation *g* of ι. Examples: the indicator of injective draws (a uniform ordered injection of the labels into the menu), independent and identically distributed draws, and any exchangeable law. For a word *w* : ι → α put:

* Stab(*w*) = {*g* : *w*∘*g* = *w*}, a group of permutations;
* mult<sub>w</sub>(*c*) = #{*i* : *w*(*i*) = *c*};
* allMatch(*w*) = {ω : col∘ω = *w*}, the draws whose sampled colours are exactly *w*;
* sameColors(*w*) = {ω : col∘ω∘*g* = *w* for some permutation *g*}, the draws whose sampled colour multiset is that of *w*.

### Lemma 5.1 (binomial and factorial bounds)

1. If 2 ≤ *s* ≤ *r* − 2 then C(*r*, 2) ≤ C(*r*, *s*).
2. Let *f* be a function on a finite set *C* with Σ<sub>c</sub> *f*(*c*) = *r*, and let *U* ⊆ *C* with 2 ≤ Σ<sub>c∈U</sub> *f*(*c*) ≤ *r* − 2. Then C(*r*, 2) Π<sub>c</sub> *f*(*c*)! ≤ *r*!.
3. If every *f*(*c*) ≤ *r* − 2 then C(*r*, 2) Π<sub>c</sub> *f*(*c*)! ≤ *r*!.

*Proof.* (1) C(*r*, *k*) is nondecreasing for *k* ≤ *r*/2. If *s* ≤ *r*/2 this gives C(*r*, 2) ≤ C(*r*, *s*). If *s* > *r*/2, symmetry gives C(*r*, *s*) = C(*r*, *r* − *s*) with 2 ≤ *r* − *s* < *r*/2. (2) Let *s* = Σ<sub>U</sub> *f*. A multinomial coefficient is an integer, so Π<sub>U</sub> *f*! divides *s*! and Π<sub>C∖U</sub> *f*! divides (*r* − *s*)!, hence Π<sub>C</sub> *f*! ≤ *s*!(*r* − *s*)!. By (1), C(*r*, 2) Π<sub>C</sub> *f*! ≤ C(*r*, *s*) *s*!(*r* − *s*)! = *r*!. (3) If some *f*(*c*) ≥ 2, apply (2) with *U* = {*c*}. Otherwise all *f*(*c*) ≤ 1, so Π *f*! = 1 and the claim is C(*r*, 2) ≤ *r*!, which holds since *r*! = C(*r*, 2) · 2 · (*r* − 2)! for *r* ≥ 2 and C(*r*, 2) = 0 for *r* < 2. ∎

Since |Stab(*w*)| = Π<sub>c</sub> mult<sub>w</sub>(*c*)!, part (3) says that C(*r*, 2)|Stab(*w*)| ≤ *r*! whenever no colour has multiplicity *r* − 1 or *r*. The identity |Stab(*w*)| = Π mult<sub>w</sub>(*c*)! is not needed below.

### Theorem 5.2 (exact exchange identity)

For every exchangeable μ and every word *w*,

```math
\Bigl(\sum_{\omega\in \mathrm{allMatch}(w)}\mu(\omega)\Bigr)\, r! \;=\; \Bigl(\sum_{\omega\in \mathrm{sameColors}(w)}\mu(\omega)\Bigr)\,|\mathrm{Stab}(w)| .
```

*Proof.* Count the weighted pairs (ω, *g*) with col∘ω∘*g* = *w* in two ways. For fixed *g*, the substitution ω′ = ω∘*g* and exchangeability give Σ<sub>ω</sub> μ(ω)[col∘ω∘*g* = *w*] = Σ<sub>ω′∈allMatch(*w*)</sub> μ(ω′). Summing over the *r*! permutations gives the left side. For fixed ω, if col∘ω∘*g*₀ = *w* then col∘ω∘*g* = *w* if and only if *w*∘(*g*₀⁻¹*g*) = *w*, so the set of such *g* is the coset *g*₀ Stab(*w*), of size |Stab(*w*)|; if no such *g*₀ exists the set is empty. Summing over ω gives the right side. ∎

### Theorem 5.3 (union-of-classes bound)

Let μ ≥ 0 be exchangeable and let *P* ⊆ ι be a union of colour classes of *w* (if *i* ∈ *P* and *w*(*j*) = *w*(*i*), then *j* ∈ *P*). Then

```math
\mu(\mathrm{allMatch}(w))\binom{r}{|P|}\;\le\;\mu(\mathrm{sameColors}(w)) .
```

*Proof.* For each *Q* ⊆ ι with |*Q*| = |*P*| choose a permutation *g*<sub>Q</sub> with *i* ∈ *Q* ⇔ *g*<sub>Q</sub>(*i*) ∈ *P*. Define *F*(τ, *Q*) = τ∘*g*<sub>Q</sub> for τ ∈ allMatch(*w*). Then col∘*F*(τ, *Q*)∘*g*<sub>Q</sub>⁻¹ = col∘τ = *w*, so *F* maps into sameColors(*w*). It is injective: write ω = τ∘*g*<sub>Q</sub>. Then *i* ∈ *Q* if and only if *g*<sub>Q</sub>(*i*) ∈ *P*, if and only if *w*(*g*<sub>Q</sub>(*i*)) equals *w*(*q*) for some *q* ∈ *P* (since *P* is a union of classes), if and only if col(ω(*i*)) ∈ *w*(*P*). So ω determines *Q*, and then τ = ω∘*g*<sub>Q</sub>⁻¹. By exchangeability μ(*F*(τ, *Q*)) = μ(τ), so the sum of μ over the image is μ(allMatch(*w*)) · C(*r*, |*P*|). Since μ ≥ 0 and the image lies in sameColors(*w*), this is at most μ(sameColors(*w*)). ∎

### Theorem 5.4 (conditional all-match bound)

Let μ ≥ 0 be exchangeable. Suppose *v* : ι → α has no colour of multiplicity *r* − 1 or *r*. Then for every word *w*

```math
\mu\bigl(\mathrm{allMatch}(w)\cap \mathrm{sameColors}(v)\bigr)\binom{r}{2}\;\le\;\mu\bigl(\mathrm{sameColors}(v)\bigr).
```

In words: conditional on the sampled colour multiset being that of *v*, every prescribed colour word has conditional mass at most 1/C(*r*, 2). For uniform ordered injections this reads: among injective draws whose colour multiset is that of *v*, the number whose colours are exactly *w* is at most a 1/C(*r*, 2) fraction.

*Proof.* If the intersection is empty there is nothing to prove. Otherwise pick ω₀ in it, with col∘ω₀ = *w* and col∘ω₀∘*g*₀ = *v*. Then *v* = *w*∘*g*₀, so *v* and *w* have the same multiplicities and sameColors(*v*) = sameColors(*w*) (compose with *g*₀⁻¹). Also allMatch(*w*) ⊆ sameColors(*w*), so the intersection is allMatch(*w*). Every colour of *w* has multiplicity at most *r* − 2. If some colour of *w* has multiplicity *s* with 2 ≤ *s* ≤ *r* − 2, let *P* be its class; Theorem 5.3 and Lemma 5.1(1) give μ(allMatch(*w*)) C(*r*, 2) ≤ μ(allMatch(*w*)) C(*r*, *s*) ≤ μ(sameColors(*w*)). If all multiplicities are at most 1 and *r* ≥ 2, let *P* consist of two labels, each a class by itself, so |*P*| = 2. If *r* < 2 then C(*r*, 2) = 0. In every case the claim holds. For uniform injections take μ(ω) = 1 if ω is injective and 0 otherwise; μ(ω∘*g*) = μ(ω) because ω∘*g* is injective if and only if ω is. ∎

**The hypothesis is needed.** If one colour has multiplicity *r* − 1 and another has multiplicity 1, Theorem 5.2 gives the conditional mass of an exact word *w* as |Stab(*w*)|/*r*! = (*r* − 1)!/*r*! = 1/*r*, which exceeds 1/C(*r*, 2) once *r* > 3. This remark follows from Theorem 5.2 and is not a separate Lean statement.

### Part B. Frequencies below *p*<sup>R</sup> and the full-denominator moment

This part generalizes a valuation step of the Phase 76 pool construction and then normalizes a restricted second moment by the full remaining pool. In the Phase 76 notation, *p* ≥ 5 is a prime with *p* ≤ *R*, *b* is a base with 3 ≤ *b* < *p* and 3 | *b*, "entries" is the finite menu of the pool, *h* ≥ 1 is a frequency, *M* and *L* are shell parameters with *p*<sup>16*R*</sup> ≤ *M* and *L* ≤ *M*, *f* is a complex sequence of modulus at most 1, score<sub>t</sub> is the Phase 76 score of the active vector of the entry *t*, and (*S*, *T*) is a pair of subsets of the menu.

### Lemma 5.5 (room)

For *R* ≥ 32 we have 2*R*² < 2<sup>R</sup>. Hence for *p* ≥ 2 and every frequency *h* ≤ 2*R*², *h* < *p*<sup>R</sup>.

*Proof.* For *R* = 32, 2 · 1024 = 2048 < 2³². If 2*R*² < 2<sup>R</sup> and *R* ≥ 3 then 2(*R* + 1)² ≤ 4*R*² < 2<sup>R+1</sup>, since (*R* + 1)² ≤ 2*R*² for *R* ≥ 3. ∎

### Input B0 (restricted second moment)

In the pool setting of Phase 76, for every frequency *h* with 1 ≤ *h* < *p*<sup>R</sup> and every nonempty *S* ⊆ entries,

```math
\frac{1}{|S|}\sum_{t\in S}\mathrm{score}_t^{\,2}\;\le\;\frac1{|S|}+p^{-4R}.
```

The Phase 76 proof assumed *h* ≤ *R*². In the module the hypothesis *h* ≤ *R*² is replaced by *h* < *p*<sup>R</sup> and the unused hypothesis *R* ≥ 32 is dropped; the only use of the frequency bound in the proof is that the *p*-adic valuation of *h* is less than *R*. This input is a kernel-verified statement in the module. Its proof is the Phase 76 argument with that single change and is not reproduced here.

### Theorem 5.6 (full denominator)

Under B0, for every *S* ⊆ *T* ⊆ entries with *T* nonempty (*S* possibly empty or very small),

```math
\frac{1}{|T|}\sum_{t\in S}\mathrm{score}_t^{\,2}\;\le\;\frac1{|T|}+p^{-4R}.
```

*Proof.* If *S* is empty the left side is 0. Otherwise B0 gives Σ<sub>S</sub> score² ≤ 1 + *p*<sup>−4R</sup>|*S*| ≤ 1 + *p*<sup>−4R</sup>|*T*|, since |*S*| ≤ |*T*|. Divide by |*T*|. The reciprocal of |*S*| never appears. ∎

### Corollary 5.7 (signed translated form)

Under the same inputs, let *M* = 2ᵏ with 16*R*² ≤ *k* and *L* ≤ 2ᵏ, let *d* be a nonzero integer with *h*|*d*| ≤ 2*R*², and let *x* be real. Then for *S* ⊆ *T* ⊆ entries with *T* nonempty,

```math
\frac1{|T|}\sum_{t\in S}\mathrm{amplitude}\bigl(x+d\cdot\mathrm{piece}_t\bigr)^2\;\le\;\frac1{|T|}+p^{-4R}.
```

*Proof.* By the Phase 76 identity for translated waves, the amplitude of the translated wave equals the score at frequency *h*|*d*|, which is at least 1 and, by Lemma 5.5, less than *p*<sup>R</sup>. Also *p*<sup>16R</sup> ≤ (2<sup>R</sup>)<sup>16R</sup> = 2<sup>16R²</sup> ≤ 2ᵏ. Apply Theorem 5.6 with *h* replaced by *h*|*d*|. ∎

### Corollary 5.8 (summable bound)

If |entries| ≤ 2|*T*| and *R* ≥ 32, then 1/|*T*| + *p*<sup>−4R</sup> ≤ 350/25<sup>R</sup>.

*Proof.* From |entries| ≤ 2|*T*|, 1/|*T*| ≤ 2/|entries|. The Phase 76 mean bound gives 1/|entries| + *p*<sup>−4R</sup> ≤ 175/25<sup>R</sup>. So 1/|*T*| + *p*<sup>−4R</sup> ≤ 2(1/|entries| + *p*<sup>−4R</sup>) ≤ 350/25<sup>R</sup>. ∎

### Scope of Part A and Part B

Part A treats the injection as an arbitrary function from labels to a menu with an exchangeable weight. Restricting the first *j* labels of a stage to a subset of labels preserves exchangeability among the retained labels; that step is not formalized. The reduction of the multiplicity hypothesis to a nonconstant pattern, the identification of *T* with a conditional pool, the Borel–Cantelli and Fubini steps, and the passage from these per-stage bounds to a statement about almost every even pattern are not part of these modules. The module proves finite and analytic lemmas, not a probability-one theorem.

## What is proved and what is not

| Section | Proved here | Not proved here |
|---|---|---|
| 1 Tag | Exact carries for tags, orientation of switches, three recurrence criteria for every real, half-scale form, winding criterion | Any recurrence for a named constant; any density statement |
| 2 Score | Score identities and sharp thresholds, margins, Fourier form, compression of conditional tables, late packet and pooled-start criteria, two finite counterexamples | Any bound on an actual histogram of an arithmetic series, or any deletion estimate |
| 3 Original | Five conditional implications for log 2 and a summability lemma | Any of the hypotheses; any recurrence of a digit of log 2 |
| 4 Repair | One thin partition for countably many prescribed patterns, with all consequences stated; necessity of the extra unit | A computable partition; patterns not eventually constant on *J*; the unrestricted all-thin statement |
| 5 Exchange | Exact exchange identity, union-of-classes and conditional all-match bounds, full-denominator normalization | The probability-one theorem for almost every even pattern |

Machine verification certifies a formal statement; it is not independent human refereeing. Finite computations that cross-check these statements are finite measurements and are not used in the proofs above.
