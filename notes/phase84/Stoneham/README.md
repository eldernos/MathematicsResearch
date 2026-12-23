# Initialized ternary Stoneham: a numerator-free coset criterion for the section exclusion

[Phase 84 D](../../../docs/phase84-dispatch.md#d--ternary-stoneham-lead-fixed-input-experiment) · [GF-611 §4](../../phase83/Joint/README.md#4-recovering-an-initialized-stoneham-numerator-from-light-blocks) · [GF-606](../../phase82/Joint/README.md#d3-outer-pair-defects-in-the-actual-ternary-stoneham-orbit) · [Starting question](../../phase83/Consolidation/proposed_roadmap.md#1-the-initialized-ternary-stoneham-seed) · [BA-322](../../../docs/barriers.md#ba-322) · [BA-327](../../../docs/barriers.md#ba-327) · [Checker](check.py) · [Reference output](expected_output.txt)

**Outcome of the Phase 84 stopping rule: a new arithmetic reduction and a precisely isolated unresolved step.** There is no proof of the two-level exclusion and no obstruction sequence. The item pauses here.

* **Paper proof.** For each section *k* ≥ 2, the statement that *every* antecedent numerator gives a heavy section is equivalent to one explicit inhomogeneous inequality. It says that no sparse balanced ternary fraction, dilated by *Q*<sub>*k*−1</sub>, comes within *Q*<sub>*k*−1</sub>/(2·3<sup>*L*<sub>*k*</sub></sup>) of the dyadic point 3<sup>*m*<sub>*k*</sub></sup>/*Q*<sub>*k*−1</sub>² modulo one (Theorem 2). The inequality contains no Stoneham numerator. Proving it for all large *k* would give the weaker full-weight exclusion with gap **one**, which is stronger than the gap two asked for.
* **Paper proof.** In 2-adic logarithmic coordinates the numerator recursion is the affine map *u* ↦ 3λ<sup>−1</sup> + 3*Q*<sub>*i*−1</sub>²*u*, where λ = Log(9)/8. The last-update coset of section *i*+1 is an arithmetic progression of windows in the centered ternary expansion of the single number 2<sup>−3<sup>*i*+1</sup></sup>. The true section is the window at an explicit position (Theorem 3).
* **Paper proof.** The double-section word equals 3<sup>*L*<sub>*k*+1</sub></sup>(*B*<sub>*k*</sub> + *z*<sub>*k*</sub>) + *B*<sub>*k*+1</sub>. The centered carry changes the balanced weight by exactly one when *z*<sub>*k*</sub> = 1 (Lemma 1). Every point of every last-update coset has section weight at least two (Proposition 4).
* **Finite certificate.** The four required controls are reproduced exactly. These are shifted starts and clipped prefixes, a fixed seed inside a tiny exceptional set, the relaxed-cap survivor *v*<sub>\*</sub> = 24, and seven of the first eight centered carries differing from the ordinary carry. Theorem 2 holds at the caps ⌊*L*<sub>*k*</sub>/64⌋ on the **full** cosets for *k* = 2,…,6. This is eight times the Phase 83 grid, which at *k* = 6 means 2<sup>243</sup> numerators. It is not progress toward large *k*.
* **Open.** Theorem 2 for all large *k*, the seed-specific weaker exclusion, the GF-611 conditional lemma and [EOP-01](../../../docs/benchmarks/open-problems.toml). No benchmark status changes. Cross-model review is not independent human peer review.

## 0. Setting

Write *Q*<sub>*i*</sub> = 2<sup>3<sup>*i*</sup></sup>, *r*<sub>*i*</sub> = ⌊log<sub>3</sub>(3<sup>*i*</sup>*Q*<sub>*i*</sub>)⌋ and *L*<sub>*i*</sub> = *r*<sub>*i*+1</sub> − *r*<sub>*i*</sub>. Put *m*<sub>*i*</sub> = *r*<sub>*i*</sub> − *i* and *M*<sub>*i*</sub> = *m*<sub>*i*</sub> + *L*<sub>*i*</sub> = *r*<sub>*i*+1</sub> − *i*. The number is α = α<sub>2,3</sub> = Σ<sub>*i*≥1</sub> 1/(3<sup>*i*</sup>*Q*<sub>*i*</sub>). Its partial sums are *P*<sub>*i*</sub> = *A*<sub>*i*</sub>/(3<sup>*i*</sup>*Q*<sub>*i*</sub>), and

~~~math
A_1=1,\qquad A_{i+1}=1+3Q_i^2A_i,\qquad R_i=3^{m_i}A_i \bmod Q_i .
~~~

Center modulo *Q*<sub>*i*</sub>: *y*<sub>*i*,0</sub> is the representative of *R*<sub>*i*</sub> in (−*Q*<sub>*i*</sub>/2, *Q*<sub>*i*</sub>/2), *y*<sub>*i*,*j*+1</sub> is that of 3*y*<sub>*i*,*j*</sub>, and *c*<sub>*i*,*j*</sub> = (3*y*<sub>*i*,*j*</sub> − *y*<sub>*i*,*j*+1</sub>)/*Q*<sub>*i*</sub> ∈ {−1, 0, 1}. All residues are odd, so there are no ties. The section word is *B*<sub>*i*</sub> = Σ<sub>*j*<*L*<sub>*i*</sub></sub> *c*<sub>*i*,*j*</sub>3<sup>*L*<sub>*i*</sub>−1−*j*</sup>. Its weight is *W*<sub>*i*</sub> = wt(*B*<sub>*i*</sub>), the number of nonzero balanced ternary digits. The end remainder is *e*<sub>*i*</sub> = *y*<sub>*i*,*L*<sub>*i*</sub></sub>. Telescoping gives

~~~math
3^{L_i}y_{i,0}=Q_iB_i+e_i,\qquad |e_i|<Q_i/2,\qquad
y_{i+1,0}=Q_i^2e_i+3^{m_{i+1}}-z_iQ_{i+1},\quad z_i\in\{0,1\}.
~~~

The cap is *C*<sub>*i*</sub> = ⌊*L*<sub>*i*</sub>/64⌋, and a section is *light* when *W*<sub>*i*</sub> ≤ *C*<sub>*i*</sub>. The cut inequalities give *Q*<sub>*i*</sub>² < 3<sup>*L*<sub>*i*</sub></sup> < 9*Q*<sub>*i*</sub>². The lengths and weights for *i* = 1,…,9 are 5, 13, 35, 103, 307, 921, 2761, 8280, 24838 and 3, 8, 22, 71, 210, 631, 1865, 5543, 16632. The caps are 0, 0, 0, 1, 4, 14, 43, 129, 388.

The GF-611 grid at level *k* − 1 writes *A*<sub>*k*−1</sub> ≡ 1 + 8*v* (mod *Q*<sub>*k*−1</sub>), where 0 ≤ *v* < *Q*<sub>*k*−1</sub>/8 and *v*<sub>\*</sub> is the true value. GF-611 builds the lists 𝓛<sub>*i*</sub> by decoding sparse blocks. Its first missing lemma is *v*<sub>\*</sub> ∉ 𝓛<sub>*k*</sub> ∩ 𝓛<sub>*k*+1</sub> for all large *k*. The weaker sufficient form asks that *W*<sub>*k*</sub> > *C*<sub>*k*</sub> or *W*<sub>*k*+1</sub> > *C*<sub>*k*+1</sub> for the true numerator. Let *D*₊(*N*) count the starts 0 ≤ *j* < *N* whose greedy ternary pair is outside {00, 22}. By GF-606, liminf *D*₊(*N*)/*N* > 0 is equivalent to the following condition. For some *H* ≥ 1 and θ > 0, every sufficiently late run of *H* sections contains one with *W*<sub>*i*</sub> > θ*L*<sub>*i*</sub>.

## 1. Boundary controls

Each control is computed exactly by the [checker](check.py) before any positive statement.

**Shifted starts and clipped prefixes (BA-322, BA-327). Finite certificate.** For *k* = 5,…,9 the checker confirms that 3 has order *Q*<sub>*k*</sub>/4 modulo *Q*<sub>*k*</sub> and that *R*<sub>*k*</sub> mod 8 ∈ {1, 3}. The start *u* = *R*<sub>*k*</sub> mod 8 therefore lies in the cycle of the true start (*t* = 0). For depth *t* = 1, 2 the start is the least residue *R*<sub>*k*</sub> mod 8*Q*<sub>*k*</sub>/*Q*<sub>*k*−*t*</sub>. Perturbing *A*<sub>*k*−*t*</sub> by 8*v* and replaying every later update changes *R*<sub>*k*</sub> by 8*v*·3<sup>*r*<sub>*k*</sub>−*k*+*t*</sup>*Q*<sub>*k*</sub>/*Q*<sub>*k*−*t*</sub> modulo *Q*<sub>*k*</sub>. The checker confirms this for five pairs (*k*, *t*) and four values of *v*.

| *k* | *L*<sub>*k*</sub> | true *W*<sub>*k*</sub> | *t* = 0 zeros / *W* | *t* = 1 zeros / *W* | *t* = 2 zeros / *W* |
| --- | --- | --- | --- | --- | --- |
| 5 | 307 | 210 | 151 / 105 | 48 / 186 | 17 / 201 |
| 6 | 921 | 631 | 458 / 306 | 151 / 484 | 49 / 589 |
| 7 | 2761 | 1865 | 1378 / 930 | 458 / 1526 | 151 / 1775 |
| 8 | 8280 | 5543 | 4137 / 2712 | 1377 / 4594 | 458 / 5201 |
| 9 | 24838 | 16632 | 12417 / 8331 | 4137 / 13767 | 1377 / 15637 |

The guaranteed leading zero-run prefixes (*m*<sub>*k*</sub> − 3 for *t* = 0; *m*<sub>*k*−*t*</sub> − 4 for fixed *t* ≥ 1) have relative length tending to 1/2, 1/6 and 1/18 (giving matching liminf lower bounds for the measured maximal runs). Clipped-prefix savings therefore fail, as in BA-327. Every one of these complete sections is still far above its cap. The controls say nothing adverse about complete sections.

**Rarity does not exclude one fixed start. Paper proof and finite certificate.** The cycle of 3 modulo *Q*<sub>*k*</sub> has *Q*<sub>*k*</sub>/4 elements. Its members whose first *j* centered digits vanish satisfy |*y*| < *Q*<sub>*k*</sub>/(2·3<sup>*j*</sup>), so their density is at most 4·3<sup>−*j*</sup> + 4/*Q*<sub>*k*</sub>. At *k* = 9 with *j* = 12417 this density is below 3<sup>−12415</sup>. The set still contains the explicit replacement start *R*<sub>9</sub> mod 8. On the 64-point GF-611 grid at *k* = 3 the true *v*<sub>\*</sub> = 24 ranks 29th of 64 (tied with *v* = 5, 28) by max(*W*<sub>3</sub>/*L*<sub>3</sub>, *W*<sub>4</sub>/*L*<sub>4</sub>). The lightest point is *v* = 23, with weights (16, 53). The displayed *O*(3<sup>−*L*<sub>*k*</sub>/8</sup>) exceptional fraction permits a singleton and therefore does not by itself exclude one prescribed point.

**Relaxed caps. Finite certificate.** An independent re-implementation of the GF-611 lists reproduces every published parameter (*s*, *t*, *w*, need) for *k* = 3,…,6. All the true-cap lists are empty, and the true block always decodes to *v*<sub>\*</sub>. With the caps relaxed to the observed 22 and 71, *v*<sub>\*</sub> = 24 and all 64 candidates stay in 𝓛<sub>3</sub> ∩ 𝓛<sub>4</sub>. Only 15 of them meet both complete caps. List membership is therefore weaker than the weight condition.

**Centered carry versus ordinary carry. Finite certificate.** The ordinary carry of concatenation is κ<sub>*i*</sub> = ⌊3<sup>*r*<sub>*i*+1</sub></sup>*P*<sub>*i*+1</sub>⌋ − ⌊3<sup>*r*<sub>*i*+1</sub></sup>*P*<sub>*i*</sub>⌋. It equals 1 exactly when (*e*<sub>*i*</sub> mod *Q*<sub>*i*</sub>)*Q*<sub>*i*</sub>² + 3<sup>*m*<sub>*i*+1</sub></sup> ≥ *Q*<sub>*i*+1</sub>. For *i* = 1,…,8 the centered carries are *z* = 1 1 1 0 1 1 1 0 and the ordinary carries are κ = 0 0 1 1 0 0 0 1. They differ at every level except *i* = 3. The centered carry must therefore be carried exactly, as in Lemma 1.

## 2. The double-section word

**Lemma 1 (Paper proof).** For *k* ≥ 1 let *y*′ be the centered representative of 3<sup>*r*<sub>*k*</sub>−*k*−1</sup>*A*<sub>*k*+1</sub> modulo *Q*<sub>*k*+1</sub>. This is the phase of *P*<sub>*k*+1</sub> at *r*<sub>*k*</sub>. Let *B*<sup>(2)</sup> be the nearest integer to 3<sup>*L*<sub>*k*</sub>+*L*<sub>*k*+1</sub></sup>*y*′/*Q*<sub>*k*+1</sub>. Then

~~~math
B^{(2)}=3^{L_{k+1}}\,(B_k+z_k)+B_{k+1},\qquad
\mathrm{wt}(B^{(2)})=\mathrm{wt}(B_k+z_k)+W_{k+1},
~~~

and wt(*B*<sub>*k*</sub> + *z*<sub>*k*</sub>) = *W*<sub>*k*</sub> ± *z*<sub>*k*</sub>. For every integer *b*, the weight satisfies wt(*b* + 1) − wt(*b*) = ±1 and wt(*b*) ≡ *b* (mod 2).

*Proof.* The phase of *P*<sub>*k*+1</sub> at *r*<sub>*k*</sub> is *y*<sub>*k*,0</sub>/*Q*<sub>*k*</sub> + 3<sup>−*L*<sub>*k*</sub></sup>τ, where τ = 3<sup>*m*<sub>*k*+1</sub></sup>/*Q*<sub>*k*+1</sub> ∈ (1/3, 1]. Since 3<sup>*L*<sub>*k*</sub></sup> > *Q*<sub>*k*</sub>² and |*y*<sub>*k*,0</sub>| ≤ *Q*<sub>*k*</sub>/2 − 1, this sum is already centered. Multiplying by 3<sup>*L*<sub>*k*</sub></sup> gives *B*<sub>*k*</sub> + *e*<sub>*k*</sub>/*Q*<sub>*k*</sub> + τ = *B*<sub>*k*</sub> + *z*<sub>*k*</sub> + *y*<sub>*k*+1,0</sub>/*Q*<sub>*k*+1</sub>. A further factor 3<sup>*L*<sub>*k*+1</sub></sup> gives 3<sup>*L*<sub>*k*+1</sub></sup>(*B*<sub>*k*</sub> + *z*<sub>*k*</sub>) + *B*<sub>*k*+1</sub> + *e*<sub>*k*+1</sub>/*Q*<sub>*k*+1</sub>, with |*e*<sub>*k*+1</sub>/*Q*<sub>*k*+1</sub>| < 1/2. Since |*B*<sub>*k*+1</sub>| ≤ (3<sup>*L*<sub>*k*+1</sub></sup> − 1)/2, the balanced digits of *B*<sup>(2)</sup> are those of *B*<sub>*k*</sub> + *z*<sub>*k*</sub> followed by those of *B*<sub>*k*+1</sub>. Bounding the high part shows that *B*<sub>*k*</sub> + *z*<sub>*k*</sub> still fits in *L*<sub>*k*</sub> digits. For the last claim, 3 ≡ 1 (mod 2) gives *b* ≡ Σ*d*<sub>*j*</sub> ≡ wt(*b*) (mod 2). Adding 1 turns a trailing run of digits 1 into −1 and then changes one digit −1 → 0 or 0 → 1. ∎

So the two-level light event is a single-window event for the explicit rational *P*<sub>*k*+1</sub>, with an exactly known weight error of one in the left half. The checker confirms the identity and the weight split for *k* = 1,…,8. The weight shifts are 1, 1, −1, 0, 1, −1, −1, 0, and the step ±1 holds on all 19682 integers *b* with |*b*| ≤ (3⁹ − 1)/2 that have *b* + 1 in the same range.

## 3. A numerator-free coset criterion

For *k* ≥ 2 and an integer *e*, put ρ<sub>*k*</sub>(*e*) = 3<sup>*m*<sub>*k*</sub></sup> + *Q*<sub>*k*−1</sub>²*e* and let *W*<sub>*k*</sub>(*e*) be the complete weight of section *k* started at ρ<sub>*k*</sub>(*e*) modulo *Q*<sub>*k*</sub>. The residues ρ<sub>*k*</sub>(*e*) modulo *Q*<sub>*k*</sub> form the **last-update coset**, the class of 3<sup>*m*<sub>*k*</sub></sup> modulo *Q*<sub>*k*−1</sub>², with *Q*<sub>*k*−1</sub> elements. For the true numerator,

~~~math
R_k\equiv 3^{m_k}\bigl(1+3Q_{k-1}^2A_{k-1}\bigr)\equiv \rho_k(e_*)\pmod{Q_k},\qquad
e_*\equiv 3^{m_k+1}A_{k-1}\equiv e_{k-1}\pmod{Q_{k-1}} .
~~~

**Theorem 2 (Paper proof).** Fix *k* ≥ 2 and an integer *C* ≥ 0. The following are equivalent.

1. *W*<sub>*k*</sub>(*e*) > *C* for every integer *e*.
2. For every integer *A*′, the section-*k* weight of the numerator 1 + 3*Q*<sub>*k*−1</sub>²*A*′ exceeds *C*. This changes every earlier antecedent and keeps the last update.
3. There are no integers *B* and *e* with |*B*| < 3<sup>*L*<sub>*k*</sub></sup>/2, wt(*B*) ≤ *C* and

~~~math
\bigl|\,Q_kB-3^{M_k}-3^{L_k}Q_{k-1}^2\,e\,\bigr|<Q_k/2 .
~~~

4. For every integer *B* with |*B*| < 3<sup>*L*<sub>*k*</sub></sup>/2 and wt(*B*) ≤ *C*, writing ‖·‖ for the distance to the nearest integer,

~~~math
\Bigl\|\,\frac{Q_{k-1}B}{3^{L_k}}-\frac{3^{m_k}}{Q_{k-1}^2}\,\Bigr\|
\;\ge\;\frac{Q_{k-1}}{2\cdot 3^{L_k}} .
~~~

When item 3 has a solution, *B* is the section word of the coset point *e* modulo *Q*<sub>*k*−1</sub>, and *e* is unique.

*Proof.* Items 1 and 2 are equivalent because *A*′ ↦ *e* = 3<sup>*m*<sub>*k*</sub>+1</sup>*A*′ is a bijection modulo *Q*<sub>*k*−1</sub>.

Suppose item 1 fails at *e*. Let *y* be the centered representative of ρ<sub>*k*</sub>(*e*). Then *y* = 3<sup>*m*<sub>*k*</sub></sup> + *Q*<sub>*k*−1</sub>²*e*′ with *e*′ ≡ *e* (mod *Q*<sub>*k*−1</sub>). The section identity 3<sup>*L*<sub>*k*</sub></sup>*y* = *Q*<sub>*k*</sub>*B* + *e*<sub>end</sub> with |*e*<sub>end</sub>| < *Q*<sub>*k*</sub>/2 is item 3 for (*B*, *e*′), since 3<sup>*L*<sub>*k*</sub></sup>·3<sup>*m*<sub>*k*</sub></sup> = 3<sup>*M*<sub>*k*</sub></sup>.

Conversely, let (*B*, *e*) satisfy item 3 and put *y* = 3<sup>*m*<sub>*k*</sub></sup> + *Q*<sub>*k*−1</sub>²*e*. Then |*y*/*Q*<sub>*k*</sub> − *B*/3<sup>*L*<sub>*k*</sub></sup>| < 1/(2·3<sup>*L*<sub>*k*</sub></sup>) and |*B*| ≤ (3<sup>*L*<sub>*k*</sub></sup> − 1)/2. Hence |*y*| < *Q*<sub>*k*</sub>/2, so *y* is the centered start. By the telescoping identity, *B* is the nearest integer to 3<sup>*L*<sub>*k*</sub></sup>*y*/*Q*<sub>*k*</sub>, which is the section word. Uniqueness of *e* holds because 3<sup>*L*<sub>*k*</sub></sup>*Q*<sub>*k*−1</sub>² > *Q*<sub>*k*</sub>. Dividing item 3 by 3<sup>*L*<sub>*k*</sub></sup>*Q*<sub>*k*−1</sub>² gives item 4. ∎

**Corollary (Conditional on the equivalent conditions of Theorem 2 at the caps for all large *k*; Paper proof of the implication).** Suppose items 1–4 hold with *C* = *C*<sub>*k*</sub> for all *k* ≥ *k*₀. Then the true sections satisfy *W*<sub>*k*</sub> > *L*<sub>*k*</sub>/64 for all *k* ≥ *k*₀. GF-606 criterion (3) holds with *H* = 1 and θ = 1/64, and therefore

~~~math
\liminf_{N\to\infty} D_+(N)/N>0 .
~~~

In particular the weaker two-level exclusion of GF-611 holds for all *k* ≥ *k*₀. The statement *v*<sub>\*</sub> ∉ 𝓛<sub>*k*</sub> ∩ 𝓛<sub>*k*+1</sub> is not implied, because the lists are only necessary conditions. It is not needed once the weights are controlled.

**What is new, compared exactly with prior work.**

* GF-606 bounds the *number* of low-energy points on the class-one sub-coset of size *Q*<sub>*k*−1</sub>/8 by 3<sup>10*L*/64</sup>. These are the points with energy at most *L*/2304, which forces weight at most *L*/64. GF-611 bounds the light *fraction* of the level-(*k* − 1) grid by *O*(3<sup>−*L*<sub>*k*</sub>/8</sup>) through lossy block lists, keeping *v*<sub>\*</sub> fixed.
* Theorem 2 instead characterizes **emptiness** on the full coset, which is eight times larger, through the complete word. It is an exact equivalence, so it does not lose the information that the lists discard.
* Item 2 shows that any bound proved uniformly for **all integer antecedents** *A*′ with only the final update imposed (without even restricting *A*′ modulo 8) is equivalent to item 4. (Restricting to *A*′ ≡ 1 (mod 8) can already raise the minimum weight strictly, e.g. at *k* = 3 where the full coset attains *W*<sub>3</sub> = 12 at *e* = 40 while the class-one sub-coset has minimum 16.) Item 4 contains no Stoneham numerator, only 3<sup>*m*<sub>*k*</sub></sup>, *Q*<sub>*k*−1</sub> and the cut length *L*<sub>*k*</sub>.
* The admissible-word count alone does not force emptiness: the number of admissible words is 3<sup>(0.083…+o(1))*L*<sub>*k*</sub></sup>, which exceeds one (the checker prints the exact lower bounds 4, 20, 72, 226, 683, 2060 on log<sub>3</sub> of this number for *k* = 4,…,9).
* The class-one sub-coset, where *A*′ ≡ 1 (mod 8), gives an equally sufficient but weaker variant.

## 4. Discrete-logarithm coordinates

Let Log be the 2-adic logarithm. On 1 + 4ℤ<sub>2</sub> it is an isometric isomorphism onto 4ℤ<sub>2</sub>, mapping 1 + 2<sup>*j*</sup>ℤ<sub>2</sub> onto 2<sup>*j*</sup>ℤ<sub>2</sub> for *j* ≥ 2. Put λ = Log(9)/8 ∈ ℤ<sub>2</sub><sup>×</sup>; the checker computes λ ≡ 47677 (mod 2¹⁶). The **centered ternary expansion** of a real *x* has digits *c*<sub>*p*</sub> = 3*y*<sub>*p*</sub> − *y*<sub>*p*+1</sub>, where *y*<sub>*p*</sub> is the representative of 3<sup>*p*</sup>*x* modulo one in [−1/2, 1/2). For *x* = 1/*Q*<sub>*i*</sub> it is purely periodic with period *Q*<sub>*i*</sub>/4.

**Theorem 3 (Paper proof).** For *i* ≥ 1 and every integer *e*,

~~~math
3^{m_{i+1}}+Q_i^2e\;\equiv\;3^{\,m_{i+1}+(Q_i^2/4)\,u}\pmod{Q_{i+1}},\qquad
u\equiv\lambda^{-1}3^{-m_{i+1}}e\pmod{Q_i}.
~~~

The last-update coset of section *i* + 1 is therefore the set of windows of length *L*<sub>*i*+1</sub> in the centered ternary expansion of 2<sup>−3<sup>*i*+1</sup></sup> that start at positions *p* ≡ *m*<sub>*i*+1</sub> (mod 2<sup>2·3<sup>*i*</sup>−2</sup>). There are 2<sup>3<sup>*i*</sup></sup> such positions **per period** of 2<sup>−3<sup>*i*+1</sup></sup> (parameterized by 0 ≤ *u* < *Q*<sub>*i*</sub>). The true section *i* + 1 is the window at

~~~math
\Pi_{i+1}=m_{i+1}+\tfrac{Q_i^2}{4}\,u_{i+1},\qquad
u_{i+1}\equiv 3\lambda^{-1}A_i\pmod{Q_i},
~~~

so that *A*<sub>*i*+1</sub> ≡ 9<sup>(*Q*<sub>*i*</sub>²/8)*u*<sub>*i*+1</sub></sup> (mod *Q*<sub>*i*+1</sub>). For *i* ≥ 2 the numerator recursion becomes the affine recurrence

~~~math
u_{i+1}\equiv 3\lambda^{-1}+3\,Q_{i-1}^2\,u_i\pmod{Q_i}.
~~~

*Proof.* Write *n* = 3<sup>*i*</sup> and *w* ≡ 3<sup>−*m*<sub>*i*+1</sub></sup>*e* (mod *Q*<sub>*i*</sub>). Then 3<sup>*m*<sub>*i*+1</sub></sup> + *Q*<sub>*i*</sub>²*e* ≡ 3<sup>*m*<sub>*i*+1</sub></sup>(1 + 2<sup>2*n*</sup>*w*) (mod 2<sup>3*n*</sup>).

* The terms of Log(1 + *y*) − *y* with *v*<sub>2</sub>(*y*) ≥ 2*n* have valuation at least 4*n* − 1 ≥ 3*n*. Hence Log(1 + 2<sup>2*n*</sup>*w*) ≡ 2<sup>2*n*</sup>*w* (mod 2<sup>3*n*</sup>).
* Since 2*n* ≥ 3, the exponent *Q*<sub>*i*</sub>²/8 is an integer. Thus 3<sup>(*Q*<sub>*i*</sub>²/4)*u*</sup> = 9<sup>(*Q*<sub>*i*</sub>²/8)*u*</sup> has logarithm 2<sup>2*n*</sup>λ*u*.
* The logarithm induces an isomorphism (1 + 2<sup>2*n*</sup>ℤ<sub>2</sub>)/(1 + 2<sup>3*n*</sup>ℤ<sub>2</sub>) ≅ 2<sup>2*n*</sup>ℤ<sub>2</sub>/2<sup>3*n*</sup>ℤ<sub>2</sub>. So both units agree modulo 2<sup>3*n*</sup> exactly when λ*u* ≡ *w* (mod 2<sup>*n*</sup>).

The true start is ρ = 3<sup>*m*<sub>*i*+1</sub></sup>*A*<sub>*i*+1</sub>, which has *w* = 3*A*<sub>*i*</sub>. The recurrence follows from *A*<sub>*i*</sub> = 1 + 3*Q*<sub>*i*−1</sub>²*A*<sub>*i*−1</sub>, since *Q*<sub>*i*−1</sub>²·*Q*<sub>*i*−1</sub> = *Q*<sub>*i*</sub>. A residue 3<sup>*p*</sup> modulo *Q*<sub>*i*+1</sub> starts the window of 1/*Q*<sub>*i*+1</sub> at position *p* by definition. ∎

**Corollary (named form of the isolated inequality).** Item 4 of Theorem 2 at level *k* is the statement **DW**<sub>*k*</sub>(*C*). It says that no window of length *L*<sub>*k*</sub> of the centered ternary expansion of 2<sup>−3<sup>*k*</sup></sup>, starting at a position *p* ≡ *m*<sub>*k*</sub> (mod 2<sup>2·3<sup>*k*−1</sup>−2</sup>), has at most *C* nonzero digits. The prescribed seed asks the same question for the single position Π<sub>*k*</sub>. The checker verifies the congruences of Theorem 3, the coset map, its bijectivity at *i* = 1, 2 and the affine recurrence for sections 2,…,8.

## 5. What elementary arguments give

**Proposition 4 (Paper proof).** For every *k* ≥ 2 and every integer *e*, *W*<sub>*k*</sub>(*e*) ≥ 2.

*Proof.* Use item 3 of Theorem 2 with Δ = *Q*<sub>*k*</sub>*B* − 3<sup>*M*<sub>*k*</sub></sup> − 3<sup>*L*<sub>*k*</sub></sup>*Q*<sub>*k*−1</sub>²*e* and |Δ| < *Q*<sub>*k*</sub>/2. Throughout, Δ ≡ −3<sup>*M*<sub>*k*</sub></sup> (mod *Q*<sub>*k*−1</sub>²) is odd.

* If *B* = 0, then 3<sup>*L*<sub>*k*</sub></sup> divides Δ. But |Δ| < *Q*<sub>*k*</sub>/2 < 3<sup>*L*<sub>*k*</sub></sup>, so Δ = 0, which contradicts oddness.
* If *B* = ε3<sup>*a*</sup> with *a* < *L*<sub>*k*</sub>, put δ = Δ/3<sup>*a*</sup>, an odd integer with |δ| < *Q*<sub>*k*</sub>/(2·3<sup>*a*</sup>) and δ ≡ ε*Q*<sub>*k*</sub> (mod 3<sup>*L*<sub>*k*</sub>−*a*</sup>).
* If 3<sup>*L*<sub>*k*</sub>−*a*</sup> > 1.5*Q*<sub>*k*</sub>, then δ = ε*Q*<sub>*k*</sub>, which contradicts |δ| < *Q*<sub>*k*</sub>/2.
* Otherwise 3<sup>*a*</sup> ≥ 3<sup>*L*<sub>*k*</sub></sup>/(1.5*Q*<sub>*k*</sub>), and |δ| < 0.75*Q*<sub>*k*</sub>²/3<sup>*L*<sub>*k*</sub></sup> < 1 forces δ = 0. ∎

At weight two the same peeling stops: for *B* = 3<sup>*a*</sup>(ε + σ3<sup>*b*</sup>) (*b* ≥ 1, *h* = *L*<sub>*k*</sub> − *a* − *b* ≥ 1), writing δ = ε*Q*<sub>*k*</sub> + 3<sup>*b*</sup>*d* with *d* = σ*Q*<sub>*k*</sub> − 3<sup>*h*</sup>*y* gives |δ| < (9/8)*Q*<sub>*k*</sub>³/3<sup>*L*<sub>*k*</sub></sup>, which still exceeds *Q*<sub>*k*</sub>/8 ≥ *Q*<sub>*k*−1</sub>². Thus the congruence δ ≡ −3<sup>*M*<sub>*k*</sub>−*a*</sup> (mod *Q*<sub>*k*−1</sub>²) alone gives no contradiction from that bound.

Two other standard methods fall short. The Liouville bound for item 4 is 1/(3<sup>*L*<sub>*k*</sub></sup>*Q*<sub>*k*−1</sub>²), which falls short of the target by the factor *Q*<sub>*k*−1</sub>³/2. Simple admissible-word counting fails for the reason given in §3. The cap ⌊*L*<sub>*k*</sub>/64⌋ grows linearly, while these elementary arguments reach only bounded weight. *Assessment, not a theorem:* we know of no method in the repository or the cited sources that bounds the weight from below by more than a constant on every coset point. For background context only (not used by any proof here), C. L. Stewart (*J. reine angew. Math.* 319 (1980), Theorem 1, pp. 63–64, verified from primary PDF) proves that for bases *a*, *b* > 1 with log *a*/log *b* irrational and *n* > 25, the *sum* of the canonical nonzero-digit counts of *n* in bases *a* and *b* exceeds (log log *n*)/(log log log *n* + *C*) − 1, which gives no direct lower bound on a single balanced ternary window.

## 6. Finite certificates

All numbers below are exact and come from [check.py](check.py).

* **Equivalence on full cosets.** At *k* = 2 (8 points) and *k* = 3 (512 points), every section word satisfies item 3 and recovers its own *e*. The 512 words at *k* = 3 are distinct. Every word that satisfies item 3 is a true section word: words of weight ≤ 6 were tested at *k* = 2 and of weight ≤ 3 at *k* = 3. The decoded and light sets coincide. The lightest point at *k* = 3 has *W*<sub>3</sub> = 12, at *e* = 40, whereas the true point *e* = 9 has 22.
* **Theorem 2 at the caps on full cosets, *k* = 2,…,6.**
  * At *k* = 2, 3 the cap is 0 and the zero word fails item 3.
  * At *k* = 4 all 207 words of weight ≤ 1 fail. Block decoding with (*s*, *t*, *w*, need) = (18, 5, 0, 4) leaves no candidate.
  * At *k* = 5 a meet-in-the-middle search over 188,499 half-words of weight ≤ 2 finds no word of weight ≤ 4 satisfying item 3. Block decoding (52, 5, 0, 1) leaves one candidate, of weight 173.
  * At *k* = 6 the coset has 2<sup>243</sup> points. Block decoding (154, 5, 2, 1) decodes 111,777 candidates, which by pigeonhole include every point of weight ≤ 14. Each candidate has complete weight above 60, so every coset point has *W*<sub>6</sub> ≥ 15.
* **Proposition 4 replayed.** For *k* = 2,…,8 every word of weight ≤ 1 fails item 3.
* **Uniform-model exponents (heuristic only).** In a model where each admissible word hits the target window independently, with probability *Q*<sub>*k*−1</sub>/3<sup>*L*<sub>*k*</sub></sup>, the expected number of light coset points is at most 3<sup>−81</sup>, 3<sup>−235</sup>, 3<sup>−694</sup>, 3<sup>−2074</sup>, 3<sup>−6216</sup> and 3<sup>−18637</sup> for *k* = 4,…,9. The model is not evidence. It explains why emptiness, rather than rarity, is the natural target, and why a counterexample to item 1 would have to come from arithmetic structure.

## 7. The isolated step, its consequence and what remains

**Open, isolated unresolved step.** Prove that for all sufficiently large *k* and every balanced *B* with |*B*| < 3<sup>*L*<sub>*k*</sub></sup>/2 and wt(*B*) ≤ ⌊*L*<sub>*k*</sub>/64⌋,

~~~math
\Bigl\|\,\frac{2^{3^{k-1}}B}{3^{L_k}}-\frac{3^{m_k}}{4^{3^{k-1}}}\,\Bigr\|\;\ge\;\frac{2^{3^{k-1}}}{2\cdot 3^{L_k}} ,
~~~

or equivalently **DW**<sub>*k*</sub>(⌊*L*<sub>*k*</sub>/64⌋). Either is a uniform, numerator-free sufficient condition. The corresponding seed-specific sufficient target for GF-606 (which also permits other gaps and thresholds), remaining open as well, is the inequality *W*<sub>*k*</sub> > *C*<sub>*k*</sub> or *W*<sub>*k*+1</sub> > *C*<sub>*k*+1</sub> for the window positions Π<sub>*k*</sub>, Π<sub>*k*+1</sub> of Theorem 3. A single light coset point at level *k* refutes Theorem 2 at that level (and unboundedly many failing levels refute the eventual uniform statement), whereas refuting the initialized two-level test requires unboundedly many consecutive light pairs along the prescribed path.

**The exact one-sided conclusion if either is proved.** liminf<sub>*N*→∞</sub> *D*₊(*N*)/*N* > 0. Equivalently, the starts whose greedy ternary pair of α<sub>2,3</sub> lies in {00, 22} have upper density strictly below one. The uniform form gives this with gap *H* = 1 and the seed-specific two-level form with *H* = 2, both with θ = 1/64 in the GF-606 weight criterion.

**What remains for EOP-01.** Ternary normality of α<sub>2,3</sub> needs every block frequency to equal 3<sup>−ℓ</sup>. The conclusion above is one inequality for one pair family. The middle pair estimate, strict discrepancy by the two-family test and all longer blocks would still be open. [BC-49](../../../docs/benchmarks/classical-constants.toml) concerns binary normality and is unaffected. EOP-01 stays **Open**, and neither benchmark is changed.

## 8. Strongest objection, hostile examples and next test

**Strongest objection.** Theorem 2 *strengthens* the target. It asks for every numerator on the coset, a set of 2<sup>3<sup>*k*−1</sup></sup> points, rather than the prescribed one. It might fail at infinitely many *k* while the seed statement holds. The reduction does not make the problem provably easier. It trades the seed for an inhomogeneous approximation of an explicit dyadic point by a dilated sparse ternary set, a problem that counting, the Liouville bound and elementary peeling all fail to reach. One may also object that item 4 is the GF-606 last-update grid with emptiness in place of counting. The answer has three parts:

* the equivalence with item 2 makes it the exact frontier of every uniform argument over all integer antecedents using only the final update;
* it removes the numerator;
* the discrete-logarithm form, which identifies the coset with a progression of windows of one dyadic expansion, is not in GF-606 or GF-611.

**Hostile examples.**

* At *k* = 3 the coset point *e* = 40 has weight 12, below the true 22.
* On the GF-611 grid, *v* = 23 is lighter than *v*<sub>\*</sub> at both levels.
* At *k* = 9 a start in the true cycle has 12417 leading zero digits.

The seed is not extremal, and uniform statements over clipped prefixes fail.

**Next test.** Prove item 4 with a fixed cap *c* for all large *k*, starting at *c* = 2, where §5 shows the elementary peeling stops. By that peeling, the case reduces to excluding small centered residues of 3<sup>*x*</sup> modulo 2<sup>2·3<sup>*k*−1</sup></sup> for *x* in explicit ranges tied to the two digit positions. Only a bound with cap growing linearly in *L*<sub>*k*</sub> bears on EOP-01. Further enumeration of levels beyond *k* = 6 is not progress.

## Evidence ledger

| Claim | Label | Evidence |
| --- | --- | --- |
| Lemma 1, double word and ±1 carry cost | Paper proof | §2; exact check for *k* ≤ 8 and −9841 ≤ *b* < 9841 |
| Theorem 2, numerator-free coset criterion | Paper proof | §3; forward check exhaustive at *k* = 2, 3; reverse check exhausted through wt ≤ 6 (*k* = 2) and wt ≤ 3 (*k* = 3) |
| Corollary, equivalent conditions ⇒ liminf *D*₊/*N* > 0 | Paper proof of the implication (uses GF-606); the hypothesis is Open | §3 |
| Theorem 3, discrete-logarithm coordinates | Paper proof | §4; exhaustive at *i* = 1, 2; 64 deterministic probes per *i* = 3,…,7; affine recurrence checked for sections 2,…,8 |
| Proposition 4, weight ≥ 2 on every coset | Paper proof | §5; exact check for *k* = 2,…,8 |
| Controls (BA-322, BA-327, rarity, relaxed caps, carries) | Finite certificate | §1 |
| Theorem 2 at the caps for *k* = 2,…,6 | Finite certificate | §6 |
| GF-611 lists re-derived, empty for *k* = 3,…,6 | Finite certificate | §1 |
| Uniform-model exponents | Heuristic, not evidence | §6 |
| Stewart (1980) Theorem 1 (context only; unused by proofs) | External input | §5 (primary PDF verified in `reviews/phase84/D-review.md`) |
| Equivalent conditions of Theorem 2 for all large *k*; seed-specific exclusion; EOP-01 | Open | §7 |

No Lean is claimed. The finite certificates are exact computations at the stated levels and do not certify later levels. Cross-model review is not independent human peer review.

## Replay

The checker uses only the standard library, with integers and exact fractions. Every check raises `SystemExit`, so optimization does not remove it. It runs in about two minutes. Replay the LF files on Hail in a private temporary directory, using SSH in batch mode and removing the directory on exit.

~~~sh
python3 -I -B check.py >plain
python3 -I -B -O check.py >optimized
cmp plain optimized
cmp plain expected_output.txt
cmp optimized expected_output.txt
~~~
