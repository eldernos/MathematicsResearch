# Phase 65 W1-E3a · Literal changes of *e*: exact identities, the Padé coefficient law and an information-equivalence barrier

Team E3a (Opus 5.5), Phase 65 Wave I. Source tree `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. The verifier is [`scripts/phase65_w1_e3a_euler_literal_opus.py`](../../scripts/phase65_w1_e3a_euler_literal_opus.py).

**Scope.** This note covers Appendix C1 of the Phase 65 brief: literal changes, the five attack directions and the stretch goal. It adds no Lean declarations and changes no benchmark status. Every digit statistic below is a finite measurement only. Cross-model AI review of this note, if any, is not independent human peer review.

Each assertion carries one evidence label: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` or `Open`. A paper proof that uses a kernel-verified lemma names that lemma. A deduction from an earlier paper-proved result names the result.

## Verdict

| Item | Outcome | Evidence label |
|---|---|---|
| OB-15: *T*(*N*)/log *N* → ∞ for binary *e* | not proved | `Open` |
| μ<sub>\*</sub>(*e*;*b*) < 2 for some base *b* | not proved | `Open` |
| *C*((*b*−1)*b*<sup>*n*</sup>) → ∞ for some base *b* | not proved | `Open` |
| Block identities, sign rule, weight bounds, *b* ∤ *P*<sub>*j*</sub>, nearestness for *g*<sub>*j*</sub> ≥ 2 in every base (§1) | proved | `Paper proof`, `Finite certificate` |
| μ<sub>\*</sub>(*x*;*b*) = 1 + limsup *g*<sub>*j*</sub>/*t*<sub>*j*</sub>, with two-sided control of the (*b*−1) cancellation (§1) | proved | `Paper proof` |
| OB-15 equivalence with exact hypotheses, endpoint conventions and both counterexamples (§2) | proved | `Paper proof`, `Finite certificate` |
| Averaging lemma for pairs and *k*-clusters, and the sparse correction (§3) | proved | `Paper proof`, `Finite certificate` |
| **Two-sided Padé coefficient law and the basis-independent floor (§4)** | proved | `Paper proof` (from kernel-verified Padé facts), `Finite certificate` |
| 2-adic shadow: adjacent marked pairs with λ > √2 − 1 force long bit runs in Padé denominators (§5) | reduction proved | `Paper proof`, `Finite certificate` |
| Excluding marked pairs at one fixed index distance *M* gives only liminf *T*(*N*)/log *N* ≥ (*M*+1)/log Λ<sup>\*</sup>, and this is sharp (§6) | proved | `Paper proof`, `Finite certificate` |
| **Information equivalence: factorial windows are exact, Padé boxes lose O(log<sub>*b*</sub> *k*) digits, sparse corrections are forced (§7)** | barrier proved | `Paper proof`, `Finite certificate` |
| Near-doubling literal changes have density zero in every base (§8) | proved | `Paper proof` (uses GF-550 (1)) |
| μ<sub>\*</sub> < 2 and superlogarithmic transitions are logically independent; a badly approximable control has μ<sub>\*</sub> = 2 (§9) | proved | `Paper proof`; the bounded partial quotients are `External input` |

**Strongest new unconditional theorem.** Theorems 4.1 and 4.2 hold for every literal change in every base. Write 2(*q*<sub>*j*</sub>, *P*<sub>*j*</sub>) in the adjacent Padé columns at the balanced index *k*. Then |β| < 3(*b*−1)*b*<sup>(*t*−*g*)/2</sup> and |α| < (4*k*+4)(*b*−1)*b*<sup>(*t*−*g*)/2</sup>, where 4*k* + 4 = O(*t*/log *t*). In **every** Padé basis the larger coefficient exceeds √((6/7)·*q*|*qe* − *P*|) > √((6/7)(*b*−1)/*b*)·*b*<sup>(*t*−*g*)/2</sup>. Bounded-coefficient sieves therefore see only *t* − *g* ≤ 2 log<sub>*b*</sub> *U* + O(1).

**New obstruction.** The new obstruction is Theorem 7.2 with Proposition 7.3 and Proposition 5.3. The factorial integers of direction (4) are an exact bijective re-encoding of the literal band, and the Padé boxes of direction (1) are equivalent to it up to log<sub>*b*</sub>((4*k*+5)(*b*−1)) + 1 digits. The sparse corrections of direction (2) are forced by the intermediate bands. No combination of sizes, signs, sparse weights or valuations at 2, 3 and 5 can exclude a digit pattern without information about *e* finer than the band. Proposition 6.1 adds that pair exclusion at any single index distance *M* improves only the constant in front of log *N*.

**First unproved lines.** See §10. For OB-15, the weakest unproved instance is the following. For one fixed λ ∈ (0, 1), adjacent λ-marked changes (*j*, *j*+1) occur for only *o*(*m*) indices *j* ≤ *m*. For μ<sub>\*</sub>(*e*;*b*) < 2, the unproved line is *t*<sub>*j*</sub> − *g*<sub>*j*</sub> ≥ δ*t*<sub>*j*</sub> eventually, for some δ > 0.

**Verifier.** stdout is 5002 bytes with SHA-256 `6f39563cf2f784ede6cd7962ed230132d9d19d113cc59787e976de4680c757b6`. The source SHA-256 is `ed055719cf391403ff8fc8df3d4f037d6e7a6a3cc8b8d88b90f1c7a4209e4448`. It runs 1,107,959 exact checks. See §11.

## 0. Notation

Let *e* = exp(1) and fix an integer base *b* ≥ 2. Write *d*<sub>*i*</sub> (*i* ≥ 1) for the fractional base-*b* digits of *e* and *F*<sub>*t*</sub> = ⌊*b*<sup>*t*</sup>*e*⌋, so *F*<sub>*t*</sub> ≡ *d*<sub>*t*</sub> (mod *b*) for *t* ≥ 1. The **literal changes** are *t*<sub>1</sub> < *t*<sub>2</sub> < ⋯, the positions *t* ≥ 1 with *d*<sub>*t*</sub> ≠ *d*<sub>*t*+1</sub>. Put

$$
g_j=t_{j+1}-t_j,\qquad a_j=d_{t_j+1},\qquad q_j=(b-1)b^{t_j},\qquad P_j=(b-1)F_{t_j}+a_j,\qquad R_j=q_je-P_j .
$$

So *d*<sub>*t*<sub>*j*</sub>+1</sub> = ⋯ = *d*<sub>*t*<sub>*j*+1</sub></sub> = *a*<sub>*j*</sub> ≠ *a*<sub>*j*+1</sub>. Write ‖*y*‖ for the distance to the nearest integer and *C*(*q*) = *q*‖*qe*‖. For *n* ≥ 0, *H*<sub>*n*</sub> is the length of the maximal constant run beginning at position *n*+1, so *H*<sub>*t*<sub>*j*</sub></sub> = *g*<sub>*j*</sub>. A change *j* is **λ-marked** if *g*<sub>*j*</sub> ≥ λ*t*<sub>*j*</sub>. Write *T*(*N*) = #{*j* : *t*<sub>*j*</sub> < *N*} and Λ<sup>\*</sup> = limsup *t*<sub>*j*+1</sub>/*t*<sub>*j*</sub>.

The Padé columns are *Q*<sub>0</sub> = *Q*<sub>1</sub> = 1 and *E*<sub>0</sub> = 1, *E*<sub>1</sub> = 3, with *V*<sub>*k*+1</sub> = (4*k*+2)*V*<sub>*k*</sub> + *V*<sub>*k*−1</sub> for both rows. Here *Q*<sub>*k*</sub> is the *D*<sub>*k*</sub> of GF-476 and GF-550. Put ε<sub>*k*</sub> = *Q*<sub>*k*</sub>*e* − *E*<sub>*k*</sub>.

- **`Kernel-verified`** (prior work, GF-476 scope: `ClassicalDigitObstructions.pade_determinant`, `pade_error_lt`). These give *Q*<sub>*k*</sub>*E*<sub>*k*+1</sub> − *Q*<sub>*k*+1</sub>*E*<sub>*k*</sub> = 2(−1)<sup>*k*</sup> and |ε<sub>*k*</sub>| < 2/*Q*<sub>*k*+1</sub>.
- **`Paper proof`** (GF-550 §1, integral representation). The sign of ε<sub>*k*</sub> is (−1)<sup>*k*</sup>, gcd(*Q*<sub>*k*</sub>, 30) = 1, and *Q*<sub>*k*+1</sub>/*Q*<sub>*k*</sub> ∈ (4*k*+2, 4*k*+3] for *k* ≥ 1.
- **`Paper proof`** (elementary). *Q*<sub>*k*+2</sub> ≥ 6*Q*<sub>*k*+1</sub> for *k* ≥ 0, and *Q*<sub>*k*</sub> ≥ *k*!.
- **`Finite certificate`** (section P). All of the above hold for *k* ≤ 466 against a certified enclosure *A*/*B* < *e* < (*A*+1)/*B* with *B* = 1100!.

For integers *q*, *P* and *k* ≥ 0 define the **coordinates**

$$
\alpha_k=(-1)^k(qE_{k+1}-PQ_{k+1}),\qquad \beta_k=(-1)^k(PQ_k-qE_k).
$$

**`Paper proof`.** The determinant identity gives the four exact relations

$$
2q=\alpha_kQ_k+\beta_kQ_{k+1},\qquad 2P=\alpha_kE_k+\beta_kE_{k+1},\qquad 2(qe-P)=\alpha_k\varepsilon_k+\beta_k\varepsilon_{k+1},
$$

$$
4q(qe-P)=2(-1)^k\alpha_k\beta_k+\Delta_k,\qquad \Delta_k=\alpha_k^2Q_k\varepsilon_k+2\alpha_k\beta_kQ_k\varepsilon_{k+1}+\beta_k^2Q_{k+1}\varepsilon_{k+1}.
$$

The last identity uses *Q*<sub>*k*</sub>ε<sub>*k*+1</sub> − *Q*<sub>*k*+1</sub>ε<sub>*k*</sub> = −2(−1)<sup>*k*</sup>. **`Finite certificate`:** the first two relations are checked at every change examined in sections D and X.

For a literal change the **balanced index** is the largest *k* with *Q*<sub>*k*</sub><sup>2</sup> ≤ *b*<sup>*t*+*g*</sup>, so *Q*<sub>*k*</sub> ≤ *b*<sup>(*t*+*g*)/2</sup> < *Q*<sub>*k*+1</sub>. Always *k* ≥ 1.

## 1. Exact identities for literal changes, in every base

**Lemma 1.1** (block identities). **`Paper proof`.** For every literal change in every base *b* ≥ 2:

1. *b*<sup>*g*<sub>*j*</sub></sup>*P*<sub>*j*</sub> = (*b*−1)*F*<sub>*t*<sub>*j*+1</sub></sub> + *a*<sub>*j*</sub>;
2. *P*<sub>*j*+1</sub> = *b*<sup>*g*<sub>*j*</sub></sup>*P*<sub>*j*</sub> + *a*<sub>*j*+1</sub> − *a*<sub>*j*</sub>;
3. *R*<sub>*j*</sub> = (*b*−1){*b*<sup>*t*<sub>*j*</sub></sup>*e*} − *a*<sub>*j*</sub> = *b*<sup>−*g*<sub>*j*</sub></sup>((*b*−1){*b*<sup>*t*<sub>*j*+1</sub></sup>*e*} − *a*<sub>*j*</sub>);
4. *P*<sub>*j*</sub> ≡ *a*<sub>*j*</sub> − *d*<sub>*t*<sub>*j*</sub></sub> (mod *b*). Hence *b* ∤ *P*<sub>*j*</sub>.

*Proof.* Since the block *t*+1, …, *t*+*g* is constant equal to *a*, *F*<sub>*t*+*g*</sub> = *b*<sup>*g*</sup>*F*<sub>*t*</sub> + *a*(*b*<sup>*g*</sup> − 1)/(*b* − 1). Multiplying by *b* − 1 and adding *a* gives (1). Identity (2) is (1) rewritten. For (3), {*b*<sup>*t*</sup>*e*} = *a*(1 − *b*<sup>−*g*</sup>)/(*b*−1) + *b*<sup>−*g*</sup>{*b*<sup>*t*+*g*</sup>*e*}. For (4), (*b*−1)*F*<sub>*t*</sub> ≡ −*d*<sub>*t*</sub>, and 0 < |*a*<sub>*j*</sub> − *d*<sub>*t*<sub>*j*</sub></sub>| ≤ *b* − 1. ∎

**`Finite certificate`** (section L). Identities (1), (2) and (4), and the constancy of every block, hold at every change of bases 2, 3, 5, 7 and 10 whose next change lies below 4096, 2560, 1760, 1450 and 1220 digits respectively. That is 2022, 1708, 1423, 1210 and 1105 changes.

**Lemma 1.2** (sign and weight). **`Paper proof`.** Put *w*<sub>*j*</sub> = *b* − 1 − *a*<sub>*j*</sub> if *a*<sub>*j*+1</sub> > *a*<sub>*j*</sub>, and *w*<sub>*j*</sub> = *a*<sub>*j*</sub> if *a*<sub>*j*+1</sub> < *a*<sub>*j*</sub>. Then 1 ≤ *w*<sub>*j*</sub> ≤ *b* − 1, sgn *R*<sub>*j*</sub> = sgn(*a*<sub>*j*+1</sub> − *a*<sub>*j*</sub>), and

$$
w_j\,b^{-g_j-1}<|R_j|<w_j\,b^{-g_j},\qquad\text{hence}\qquad b^{-g_j-1}<|R_j|<(b-1)\,b^{-g_j}.
$$

*Proof.* The number *y* = {*b*<sup>*t*<sub>*j*+1</sub></sup>*e*} lies in the open cell (*a*<sub>*j*+1</sub>/*b*, (*a*<sub>*j*+1</sub>+1)/*b*), which is open because *e* is irrational. If *a*<sub>*j*+1</sub> > *a*<sub>*j*</sub>, then *y* > (*a*<sub>*j*</sub>+1)/*b* gives (*b*−1)*y* − *a*<sub>*j*</sub> > *w*<sub>*j*</sub>/*b*, and *y* < 1 gives (*b*−1)*y* − *a*<sub>*j*</sub> < *w*<sub>*j*</sub>. If *a*<sub>*j*+1</sub> < *a*<sub>*j*</sub>, then *y* < *a*<sub>*j*</sub>/*b* gives *a*<sub>*j*</sub> − (*b*−1)*y* > *w*<sub>*j*</sub>/*b*, and *y* > 0 gives *a*<sub>*j*</sub> − (*b*−1)*y* < *w*<sub>*j*</sub>. Apply Lemma 1.1(3). ∎ **`Finite certificate`:** the sign rule and both weight bounds hold at all changes of section L.

**Corollary 1.3** (nearestness). **`Paper proof`.** If *b* = 2 or *g*<sub>*j*</sub> ≥ 2, then |*R*<sub>*j*</sub>| < 1/2, so *P*<sub>*j*</sub> is the nearest integer to *q*<sub>*j*</sub>*e*. Indeed |*R*<sub>*j*</sub>| < (*b*−1)/*b*<sup>2</sup> < 1/2 for *g*<sub>*j*</sub> ≥ 2, and |*R*<sub>*j*</sub>| < 2<sup>−*g*<sub>*j*</sub></sup> ≤ 1/2 in binary. If *b* ≥ 3 and *g*<sub>*j*</sub> = 1, nearestness can fail, and failure requires *w*<sub>*j*</sub> > *b*/2.

**`Finite certificate`** (section L). The numbers of non-nearest numerators, all with *g*<sub>*j*</sub> = 1, are:

| Base | Non-nearest | Changes with *g*<sub>*j*</sub> = 1 |
|---|---|---|
| 2 | 0 | 996 |
| 3 | 281 | 1139 |
| 5 | 273 | 1148 |
| 7 | 238 | 1013 |
| 10 | 260 | 1004 |

The first failures (*t*<sub>*j*</sub>, *a*<sub>*j*</sub>, *a*<sub>*j*+1</sub>) are (14,2,0), (26,2,0), (30,0,2) and (40,0,2) in base 3, and (1,1,8), (2,8,2), (3,2,8) and (4,8,1) in base 10.

**Binary specifics.** **`Paper proof`.** In binary *w*<sub>*j*</sub> = 1. The digits *a*<sub>*j*</sub> alternate, so *a*<sub>*j*+1</sub> − *a*<sub>*j*</sub> = sgn *R*<sub>*j*</sub> = ±1 with alternating sign. *P*<sub>*j*</sub> is odd by Lemma 1.1(4), it is nearest, and 2<sup>−*g*<sub>*j*</sub>−1</sup> < |*R*<sub>*j*</sub>| < 2<sup>−*g*<sub>*j*</sub></sup>. **`Finite certificate`:** all of this holds at 2022 changes.

**Lemma 1.4** (run–distance sandwich). **`Paper proof`.** Let *x* be a real number whose base-*b* digits are not eventually constant. For every *n* ≥ 0,

$$
b^{-H_n-1}<\|(b-1)b^nx\|<(b-1)\,b^{-H_n}.
$$

*Proof.* Lemmas 1.1 and 1.2 with *t* = *n* and *g* = *H*<sub>*n*</sub> show that δ = (*b*−1)*b*<sup>*n*</sup>*x* − (*b*−1)⌊*b*<sup>*n*</sup>*x*⌋ − *d*<sub>*n*+1</sub> satisfies *w b*<sup>−*H*<sub>*n*</sub>−1</sup> < |δ| < *w b*<sup>−*H*<sub>*n*</sub></sup> with 1 ≤ *w* ≤ *b* − 1. Since *H*<sub>*n*</sub> ≥ 1, |δ| < (*b*−1)/*b*. Hence ‖(*b*−1)*b*<sup>*n*</sup>*x*‖ = min(|δ|, 1 − |δ|), and 1 − |δ| > 1/*b* > *b*<sup>−*H*<sub>*n*</sub>−1</sup>. ∎

**`Finite certificate`** (section S). The sandwich holds at every start *n* whose run ends inside the computed range: 4093 starts in base 2, 2558 in base 3 and 1219 in base 10.

**Corollary 1.5** (exponent and costs). **`Paper proof`.** Let *x* be irrational with literal changes (*t*<sub>*j*</sub>).

1. Use the repository definitions in [`Phase64MonicQuadraticAndWindows.lean`](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L167-L179): `radixDist b x p` = ‖*b*<sup>*p*</sup>(*b*−1)*x*‖, `MuStarLE b x μ`, and `muStar` as the infimum over μ ≥ 1. Then `MuStarLE b x μ` holds iff limsup *H*<sub>*p*</sub>/*p* ≤ μ − 1. Hence, when finite,
   $$
   \mu_*(x;b)=1+\limsup_{p\to\infty}\frac{H_p}{p}=1+\limsup_{j\to\infty}\frac{g_j}{t_j}.
   $$
   The second equality holds because *H*<sub>*p*</sub>/*p* = (*t*<sub>*j*+1</sub> − *p*)/*p* is largest at *p* = *t*<sub>*j*</sub> on each block.
2. The reverse direction asked for in the stretch is the left inequality of Lemma 1.4. A run bound *H*<sub>*p*</sub> ≤ *h* gives ‖(*b*−1)*b*<sup>*p*</sup>*x*‖ > *b*<sup>−*h*−1</sup>. The factor *b* − 1 never cancels by more than one further factor of *b*.
3. The minimum of *b*<sup>*n*</sup>‖(*b*−1)*b*<sup>*n*</sup>*x*‖ over *t*<sub>*j*</sub> ≤ *n* < *t*<sub>*j*+1</sub> lies in (*b*<sup>*t*<sub>*j*</sub>−*g*<sub>*j*</sub>−1</sup>, (*b*−1)*b*<sup>*t*<sub>*j*</sub>−*g*<sub>*j*</sub></sup>). Hence liminf<sub>*n*</sub> *C*((*b*−1)*b*<sup>*n*</sup>) = ∞ iff *t*<sub>*j*</sub> − *g*<sub>*j*</sub> → ∞.
4. In particular μ<sub>\*</sub>(*e*;*b*) < 2 iff limsup *g*<sub>*j*</sub>/*t*<sub>*j*</sub> < 1, and μ<sub>\*</sub>(*e*;*b*) = 1 iff *g*<sub>*j*</sub> = *o*(*t*<sub>*j*</sub>).

*Proof of (3).* On the block, *H*<sub>*n*</sub> = *t*<sub>*j*+1</sub> − *n*. So *b*<sup>*n*</sup>‖·‖ > *b*<sup>2*n*−*t*<sub>*j*+1</sub>−1</sup> ≥ *b*<sup>*t*<sub>*j*</sub>−*g*<sub>*j*</sub>−1</sup>, and at *n* = *t*<sub>*j*</sub> the value is below (*b*−1)*b*<sup>*t*<sub>*j*</sub>−*g*<sub>*j*</sub></sup>. ∎

**`Finite certificate`:** block minima are checked at 2022, 1708 and 1104 changes in bases 2, 3 and 10.

## 2. The OB-15 equivalence with exact hypotheses

**Theorem 2.1.** **`Paper proof`.** Let *x* be irrational. Consider the three statements:

- (i) *T*(*N*)/log *N* → ∞;
- (ii) (log *t*<sub>*m*</sub>)/*m* → 0;
- (iii) for every λ > 0, #{*j* ≤ *m* : *g*<sub>*j*</sub> ≥ λ*t*<sub>*j*</sub>} = *o*(*m*).

Then (i) ⇔ (ii) ⇒ (iii) unconditionally, and (iii) ⇒ (ii) when Λ<sup>\*</sup> < ∞.

*Endpoint conventions.* *T*(*t*<sub>*m*</sub>) = *m* − 1, and *T*(*N*) = *m* for *t*<sub>*m*</sub> < *N* ≤ *t*<sub>*m*+1</sub>. **`Finite certificate`:** both are checked for *m* < 200 in binary.

*Proof.*

- (ii) ⇒ (i). For *N* ∈ (*t*<sub>*m*</sub>, *t*<sub>*m*+1</sub>], *T*(*N*)/log *N* ≥ *m*/log *t*<sub>*m*+1</sub> → ∞.
- (i) ⇒ (ii). Take *N* = *t*<sub>*m*</sub>: (*m* − 1)/log *t*<sub>*m*</sub> → ∞.
- (ii) ⇒ (iii). If ≥ ρ*m* indices *j* ≤ *m* are λ-marked for infinitely many *m*, then *t*<sub>*m*+1</sub> ≥ (1+λ)<sup>ρ*m*</sup>*t*<sub>1</sub>.
- (iii) ⇒ (ii). Telescope log *t*<sub>*m*+1</sub> − log *t*<sub>*j*<sub>0</sub></sub> = Σ log(1 + *g*<sub>*j*</sub>/*t*<sub>*j*</sub>). The terms are nonnegative. Unmarked terms are below log(1+λ). Marked terms are at most log(Λ<sup>\*</sup> + 1) for *j* ≥ *j*<sub>0</sub>. Hence limsup (log *t*<sub>*m*</sub>)/*m* ≤ log(1+λ) for every λ > 0. ∎

**Counterexamples 2.2.** **`Paper proof`.**

1. *The hypothesis Λ<sup>\*</sup> < ∞ cannot be dropped.* Start with *t*<sub>1</sub> ≥ 2 and use unit gaps, except *t*<sub>*j*+1</sub> = *t*<sub>*j*</sub><sup>2</sup> at *j* = 2<sup>*i*</sup>. For every λ only O(log *m*) indices *j* ≤ *m* are marked, so (iii) holds. But log *t*<sub>*m*</sub> ≫ *m* along *m* = 2<sup>*i*</sup>, so (ii) fails.
2. *One λ is not enough.* All gaps *g*<sub>*j*</sub> = ⌈λ′*t*<sub>*j*</sub>⌉ with 0 < λ′ < λ have only finitely many λ-marked changes, yet log *t*<sub>*m*</sub> ≍ *m* log(1+λ′).

**Proposition 2.3** (Λ<sup>\*</sup> ≤ 2 for *e*).

- **`Lean-supported paper proof`** (binary). `ClassicalDigitObstructions.euler_binary_run_eventually_lt_index` (GF-476) gives *H*<sub>*n*</sub> < *n* eventually. So *g*<sub>*j*</sub> ≤ *t*<sub>*j*</sub> − 1 and *t*<sub>*j*+1</sub> < 2*t*<sub>*j*</sub> eventually.
- **`Paper proof`** (every base, from the kernel-verified Padé facts). The integer pair (α, β) ≠ (0, 0). Theorem 4.1 gives 1 ≤ max(|α|, |β|) < (4*k*+4)(*b*−1)*b*<sup>(*t*<sub>*j*</sub>−*g*<sub>*j*</sub>)/2</sup>, and *k*! ≤ *Q*<sub>*k*</sub> ≤ *b*<sup>(*t*<sub>*j*</sub>+*g*<sub>*j*</sub>)/2</sup>. Hence *g*<sub>*j*</sub> < *t*<sub>*j*</sub> + 2 log<sub>*b*</sub>((4*k*+4)(*b*−1)) = *t*<sub>*j*</sub> + O<sub>*b*</sub>(log *t*<sub>*j*</sub>). (By contrast, the bare irrationality exponent μ(*e*) = 2 yields only *g*<sub>*j*</sub> ≤ (1+ε)*t*<sub>*j*</sub>; the stronger O<sub>*b*</sub>(log *t*<sub>*j*</sub>) bound also follows classically from *e*'s regular continued fraction with partial quotients *a*<sub>*n*</sub> = O(*n*).)

Consequently, for *e* in every base, (i) ⇔ (iii). **`Paper proof`.**

## 3. Averaging and the sparse correction

**Lemma 3.1** (pairs). **`Paper proof`.** Let *S* ⊆ {1, …, *m*} have *K* ≥ ρ*m* elements, with 0 < ρ ≤ 1, and put *M* = ⌈4/ρ⌉. Then at least *G* ≥ *K* − 1 − ⌊(*m*−1)/(*M*+1)⌋ consecutive pairs of *S* have index difference ≤ *M*. Moreover, at least ⌈max(*G*,0)/2⌉ > 3ρ*m*/8 − 1/2 of them are pairwise disjoint.

*Proof.* The *K* − 1 consecutive gaps sum to at most *m* − 1, so at most ⌊(*m*−1)/(*M*+1)⌋ of them exceed *M*. Choosing alternate good pairs gives disjoint pairs. Then *G* ≥ ρ*m* − 1 − *m*/(*M*+1) > (3/4)ρ*m* − 1, because *M* + 1 > 4/ρ. ∎

**Lemma 3.2** (*k*-clusters). **`Paper proof`.** Put *L*<sub>*k*</sub> = ⌈2*k*/ρ⌉ and cut *S*, in order, into ⌊*K*/*k*⌋ blocks of *k* consecutive elements. Then at least ⌊*K*/*k*⌋ − ⌊(*m*−1)/(*L*<sub>*k*</sub>+1)⌋ > ρ*m*/(2*k*) − 1 blocks have span ≤ *L*<sub>*k*</sub>. The spans of the disjoint blocks sum to at most *m* − 1. ∎

**`Finite certificate`** (section V). Lemmas 3.1 and 3.2 are checked exhaustively: 104,824 cases with *m* ≤ 14, ρ ∈ {1/2, 1/3, 1/4, 2/5} and *k* ∈ {2, 3}.

**Corollary 3.3.** **`Paper proof`.** For *e*, OB-15 follows from either of two statements:

- **(P)** for every λ > 0 and *M* ≥ 1, the number of *j* ≤ *m* such that *j* and some *j*′ ∈ (*j*, *j*+*M*] are both λ-marked is *o*(*m*);
- **(C)** for all λ, ρ > 0 there is a *k* ≥ 2 such that fewer than ρ*m*/(2*k*) − 1 disjoint λ-marked *k*-clusters of span ≤ ⌈2*k*/ρ⌉ occur among *j* ≤ *m*, for all large *m*.

Use Proposition 2.3, Theorem 2.1 and Lemmas 3.1 and 3.2.

**Lemma 3.4** (sparse correction). **`Paper proof`.** For *u* = *t*<sub>*j*</sub>, *v* = *t*<sub>*j*+*r*</sub> and *r* ≥ 1, put *c* = *c*<sub>*j*,*r*</sub> = *P*<sub>*j*+*r*</sub> − *b*<sup>*v*−*u*</sup>*P*<sub>*j*</sub>. Then

$$
c=\sum_{s=0}^{r-1}(a_{j+s+1}-a_{j+s})\,b^{\,v-t_{j+s+1}}=b^{v-u}R_j-R_{j+r},\qquad P_{j+r}q_j-P_jq_{j+r}=q_j\,c .
$$

In binary, *c* = σ<sub>*j*</sub>(2<sup>*v*−*t*<sub>*j*+1</sub></sup> − 2<sup>*v*−*t*<sub>*j*+2</sub></sup> + ⋯ ± 1) with σ<sub>*j*</sub> = sgn *R*<sub>*j*</sub>, and *c* is odd. Whenever |*R*<sub>*j*+*r*</sub>| < 1/2, *c* is the nearest integer to *b*<sup>*v*−*u*</sup>*R*<sub>*j*</sub>. This holds when *b* = 2 or *g*<sub>*j*+*r*</sub> ≥ 2.

*Proof.* Iterate Lemma 1.1(2). Then use *q*<sub>*j*+*r*</sub> = *b*<sup>*v*−*u*</sup>*q*<sub>*j*</sub>. ∎

**`Finite certificate`** (section X). The sparse formula, the enclosure of *c* = *b*<sup>*v*−*u*</sup>*R*<sub>*j*</sub> − *R*<sub>*j*+*r*</sub>, the cross relation, and the oddness of *c* in binary are checked for *r* = 1, …, 4 at 260 starts per *r*. That is 1040 pairs in each of bases 2, 3 and 10.

## 4. Direction (1): the Padé lattice at the balanced index

**Theorem 4.1** (two-sided coefficient law). **`Paper proof`** from `pade_determinant` and `pade_error_lt`, the ratio window and Lemma 1.2. Take any literal change in any base *b* ≥ 2, with (α, β) its coordinates at the balanced index *k*. Then

$$
|\beta|<3(b-1)\,b^{(t-g)/2},\qquad |\alpha|<(4k+4)(b-1)\,b^{(t-g)/2},
$$

and, whenever 4*k* + 6 > 2*b*(*b*−1),

$$
|\alpha|>\Bigl(\frac1b-\frac{2(b-1)}{4k+6}\Bigr)b^{(t-g)/2}.
$$

Moreover α ≡ β (mod 2), and in binary both are odd. For *b* ∈ {2, 3, 10} with *Q*<sub>*k*</sub> > 1, both α ≠ 0 and β ≠ 0.

*Proof.* Expanding the definitions gives β = (−1)<sup>*k*</sup>(*q*ε<sub>*k*</sub> − *Q*<sub>*k*</sub>*R*) and α = (−1)<sup>*k*</sup>(*Q*<sub>*k*+1</sub>*R* − *q*ε<sub>*k*+1</sub>). Use *q* = (*b*−1)*b*<sup>*t*</sup>, |*R*| < (*b*−1)*b*<sup>−*g*</sup>, *Q*<sub>*k*</sub> ≤ *b*<sup>(*t*+*g*)/2</sup> < *Q*<sub>*k*+1</sub> ≤ (4*k*+3)*Q*<sub>*k*</sub> and *Q*<sub>*k*+2</sub> ≥ (4*k*+6)*Q*<sub>*k*+1</sub>.

- β: |β| < 2*q*/*Q*<sub>*k*+1</sub> + *Q*<sub>*k*</sub>|*R*| < 2(*b*−1)*b*<sup>(*t*−*g*)/2</sup> + (*b*−1)*b*<sup>(*t*−*g*)/2</sup>.
- α above: |α| < (4*k*+3)(*b*−1)*b*<sup>(*t*−*g*)/2</sup> + (*b*−1)*b*<sup>(*t*−*g*)/2</sup>/(2*k*+3).
- α below: |α| > *Q*<sub>*k*+1</sub>|*R*| − 2*q*/*Q*<sub>*k*+2</sub>, with *Q*<sub>*k*+1</sub>|*R*| > *b*<sup>(*t*+*g*)/2</sup>*b*<sup>−*g*−1</sup>.
- Parity: the *Q*<sub>*k*</sub> are odd and 2*q* = α*Q*<sub>*k*</sub> + β*Q*<sub>*k*+1</sub>, so α ≡ β (mod 2). In binary *q* is even while *P*, *Q*<sub>*k*</sub> and *E*<sub>*k*</sub> are odd, so *PQ*<sub>*k*</sub> − *qE*<sub>*k*</sub> is odd, hence β is odd, and likewise α is odd.
- Nonvanishing: β = 0 forces *Q*<sub>*k*</sub> | *q*, because gcd(*Q*<sub>*k*</sub>, *E*<sub>*k*</sub>) = 1. But gcd(*Q*<sub>*k*</sub>, 30) = 1, and the prime factors of *q* lie in {2, 3, 5} for these bases. The same argument applies to α with *Q*<sub>*k*+1</sub>. ∎

This answers the request of direction (1) for a poly(*t*)·*b*<sup>(*t*−*g*)/2</sup> bound before any sieve. Since *k*! ≤ *Q*<sub>*k*</sub>, the factor 4*k* + 4 is O(*t*/log *t*).

**Theorem 4.2** (basis-independent floor). **`Paper proof`.** For all integers *q* ≥ 1 and *P*, and **every** *k* ≥ 0,

$$
\max(|\alpha_k|,|\beta_k|)^2>\tfrac67\,q\,|qe-P| .
$$

For a literal change the right side exceeds (6/7)(*b*−1)*b*<sup>*t*−*g*−1</sup>.

*Proof.* Let *m* = max(|α<sub>*k*</sub>|, |β<sub>*k*</sub>|) and *R* = *qe* − *P* ≠ 0.

- From 2*q* = α<sub>*k*</sub>*Q*<sub>*k*</sub> + β<sub>*k*</sub>*Q*<sub>*k*+1</sub> and *Q*<sub>*k*</sub> ≤ *Q*<sub>*k*+1</sub>, *m* ≥ *q*/*Q*<sub>*k*+1</sub>.
- From 2*R* = α<sub>*k*</sub>ε<sub>*k*</sub> + β<sub>*k*</sub>ε<sub>*k*+1</sub>, |2*R*| < *m*(2/*Q*<sub>*k*+1</sub> + 2/*Q*<sub>*k*+2</sub>) ≤ (7/3)*m*/*Q*<sub>*k*+1</sub>, because *Q*<sub>*k*+2</sub> ≥ 6*Q*<sub>*k*+1</sub>.
- Multiply the two bounds. ∎

**Corollary 4.3** (what bounded-coefficient methods can see). **`Paper proof`.**

1. At the balanced index the coefficients are within a factor O(*k*) of *b*<sup>(*t*−*g*)/2</sup> on both sides. No Padé basis gives coefficients below √((6/7)*C*(*q*)).
2. A method that needs max(|α<sub>*k*</sub>|, |β<sub>*k*</sub>|) ≤ *U* at some index *k* applies only to literal changes with *t* − *g* < 2 log<sub>*b*</sub> *U* + 1 + log<sub>*b*</sub>(7/(6(*b*−1))). This covers the bounded-pair and half-integer sieves of GF-476, GF-482, GF-503 and GF-550.
3. A λ-marked change with λ*t* ≤ *g* ≤ (1 − δ)*t* has coefficients larger than √((6/7)(*b*−1)) *b*<sup>(δ*t*−1)/2</sup> in every basis, which is exponential in *t*.

**Proposition 4.4** (half-integer remainder). **`Paper proof`.** For *k* ≥ 1 and *U* = max(|α<sub>*k*</sub>|, |β<sub>*k*</sub>|),

$$
|\Delta_k|<U^2\frac{4k+5}{(2k+1)(2k+3)}<\frac{U^2}{k}.
$$

The bound guarantees the half-integer rigidity |Δ<sub>*k*</sub>| < 1 only when *U*<sup>2</sup> ≤ *k*. By Theorem 4.2 that forces *C*(*q*) < 7*k*/6, which means *t* − *g* < log<sub>*b*</sub> *k* + O<sub>*b*</sub>(1) for literal changes.

*Proof.* We have |*Q*<sub>*k*</sub>ε<sub>*k*</sub>| < 2/(4*k*+2), |*Q*<sub>*k*</sub>ε<sub>*k*+1</sub>| < 2/((4*k*+2)(4*k*+6)) and |*Q*<sub>*k*+1</sub>ε<sub>*k*+1</sub>| < 2/(4*k*+6). ∎

**`Finite certificate`** (section D).

- Theorem 4.1, parity and nonvanishing hold at all 2022, 1708 and 1105 changes in bases 2, 3 and 10.
- The floor of Theorem 4.2 holds at the indices *k* − 3, …, *k* + 3 around each balanced index.
- |Δ<sub>*k*</sub>| < 1 occurs at only 2, 1 and 0 changes, all with *t* − *g* ≤ 0.
- For binary changes with *t* ≥ 64, bit_length(α<sup>2</sup>) − (*t* − *g*) ranges over −1 … 20 across 1981 changes. This is a finite measurement consistent with Theorem 4.1.

## 5. Direction (2): transfer matrices, the cross determinant and the 2-adic shadow

Let *u* = *t*<sub>*j*</sub>, *v* = *t*<sub>*j*+*r*</sub> and *c* = *c*<sub>*j*,*r*</sub>. Let *k* and *k*′ be the balanced indices of the two ends, with (α, β) and (α′, β′) the corresponding coordinates. Put *S*<sub>*i*</sub> = ((0, 1), (1, 4*i*+2)) and *T* = *S*<sub>*k*′</sub> ⋯ *S*<sub>*k*+1</sub>.

**Lemma 5.1** (transfer). **`Paper proof`.** det *T* = (−1)<sup>*k*′−*k*</sup>, and *T* maps the column pair (*Q*<sub>*k*</sub>, *Q*<sub>*k*+1</sub>) to (*Q*<sub>*k*′</sub>, *Q*<sub>*k*′+1</sub>), and likewise for *E*. The second end in the first basis has coordinates

$$
(\alpha'',\beta'')=(\alpha',\beta')\,T=b^{v-u}(\alpha,\beta)+(-1)^kc\,(-Q_{k+1},\,Q_k),
$$

and the cross determinant is

$$
\alpha\beta''-\alpha''\beta=2(-1)^k q_j\,c .
$$

*Proof.* The coordinates are linear in (*q*, *P*), with (*q*<sub>*j*+*r*</sub>, *P*<sub>*j*+*r*</sub>) = (*b*<sup>*v*−*u*</sup>*q*<sub>*j*</sub>, *b*<sup>*v*−*u*</sup>*P*<sub>*j*</sub> + *c*). Then use 2*q*<sub>*j*</sub> = α*Q*<sub>*k*</sub> + β*Q*<sub>*k*+1</sub>. ∎

**Proposition 5.2** (2-adic shadow). **`Paper proof`.**

1. Modulo *b*<sup>*v*−*u*</sup>, β′ ≡ (−1)<sup>*k*′</sup>*cQ*<sub>*k*′</sub> and α′ ≡ −(−1)<sup>*k*′</sup>*cQ*<sub>*k*′+1</sub>. Whenever *b*<sup>*v*−*u*</sup> > 2|β′|, β′ **equals** the centered residue of (−1)<sup>*k*′</sup>*cQ*<sub>*k*′</sub> modulo *b*<sup>*v*−*u*</sup>.
2. By Theorem 4.1 this holds whenever *b*<sup>*v*−*u*</sup> > 6(*b*−1)*b*<sup>(*v*−*g*<sub>*j*+*r*</sub>)/2</sup>. For an adjacent pair (*r* = 1) the condition reads *g*<sub>*j*</sub> + *g*<sub>*j*+1</sub> > *t*<sub>*j*</sub> + 2 log<sub>*b*</sub>(6(*b*−1)). Both changes λ-marked gives *g*<sub>*j*</sub> + *g*<sub>*j*+1</sub> ≥ (2λ + λ<sup>2</sup>)*t*<sub>*j*</sub>. The condition then follows for all large *t*<sub>*j*</sub> whenever **λ > √2 − 1**, and this threshold is sharp for minimally marked pairs. Suppose instead that all *r* + 1 changes *j*, …, *j*+*r* are λ-marked. Then *v* ≥ (1+λ)<sup>*r*</sup>*u* and *g*<sub>*j*+*r*</sub> ≥ λ*v*, so the condition holds for all large *u* once (1+λ)<sup>*r*+1</sup> > 2.
3. *Binary consequence.* Here *c* = σ<sub>*j*</sub> = ±1 for *r* = 1. An adjacent λ-marked pair with λ > √2 − 1 forces the centered residue of *Q*<sub>*k*′</sub> modulo 2<sup>*g*<sub>*j*</sub></sup> to have absolute value < 3·2<sup>(*t*<sub>*j*+1</sub>−*g*<sub>*j*+1</sub>)/2</sup>. Equivalently, the bits of *Q*<sub>*k*′</sub> in positions *h*, …, *g*<sub>*j*</sub> − 1 are all equal, with *h* = ⌈(*t*<sub>*j*+1</sub> − *g*<sub>*j*+1</sub>)/2 + log<sub>2</sub> 3⌉. This is a run of about *g*<sub>*j*</sub> − (1−λ)*t*<sub>*j*+1</sub>/2 equal bits at a prescribed place in a Padé denominator of about (*t*<sub>*j*+1</sub> + *g*<sub>*j*+1</sub>)/2 bits.

**Proposition 5.3** (what the correction carries). **`Paper proof`.**

1. *Free versus true corrections.* By Lemma 3.4, the band of *R*<sub>*j*+*r*</sub> forces *c* to be the nearest integer to *b*<sup>*v*−*u*</sup>*R*<sub>*j*</sub>. Every other integer *c*′ of the same size gives |*b*<sup>*v*−*u*</sup>*R*<sub>*j*</sub> − *c*′| > 1/2, which is not a literal residue. The sparse form of *c* is therefore equivalent to the statement that positions *u*+1, …, *v* form exactly *r* runs.
2. *Binary, r = 1 and r = 2.* For *r* = 1, *c* = σ<sub>*j*</sub> and |*R*<sub>*j*+1</sub>| = 1 − 2<sup>*g*<sub>*j*</sub></sup>|*R*<sub>*j*</sub>|. So the adjacent pair is the single band 2<sup>*g*<sub>*j*</sub></sup>|*R*<sub>*j*</sub>| ∈ (1 − 2<sup>−*g*<sub>*j*+1</sub></sup>, 1 − 2<sup>−*g*<sub>*j*+1</sub>−1</sup>). For *r* = 2, *c* = σ<sub>*j*</sub>(2<sup>*g*<sub>*j*+1</sub></sup> − 1).
3. *Valuations.* Since gcd(*Q*<sub>*k*′</sub>, 30) = 1, the congruences of Proposition 5.2 give *v*<sub>ℓ</sub>(β′) = *v*<sub>ℓ</sub>(α′) = *v*<sub>ℓ</sub>(*c*) for every prime ℓ ∈ {2, 3, 5} with ℓ<sup>*v*<sub>ℓ</sub>(*c*)+1</sup> dividing *b*<sup>*v*−*u*</sup>. For primes in {2, 3, 5} that do not divide *b*, the congruences give nothing. In binary the information is exactly oddness.
4. *Consequence.* Every identity of Lemmas 3.4 and 5.1 and every congruence of Proposition 5.2 holds for **every** real number with the given *r*-run pattern. These identities hold with the same *c*, the same coordinates modulo *b*<sup>*v*−*u*</sup>, and the same parities. Size, sparse weight and valuations at 2, 3 and 5 therefore cannot force more than *M* summands or produce incompatible congruences along a block of exceptional Padé indices. Any exclusion needs the sizes of the coordinates, which encode the digits of *e* itself (§7).

**`Finite certificate`** (section X). For 1040 pairs per base in bases 2, 3 and 10, the following are checked: the transfer identity; both denominator and numerator equations in both bases; det *T*; *T* applied to both columns; the cross determinant; *P*<sub>*j*+*r*</sub>*q*<sub>*j*</sub> − *P*<sub>*j*</sub>*q*<sub>*j*+*r*</sub> = *q*<sub>*j*</sub>*c*; and both shadow congruences. The centered-residue case *b*<sup>*v*−*u*</sup> > 2|β′| occurs at 12, 12 and 4 pairs. At each of them β′ equals the centered residue.

## 6. Direction (3): finite clusters before the density limit

**Proposition 6.1** (a single index distance gives only a constant). **`Paper proof`.** Let *x* be irrational with 1 < Λ<sup>\*</sup> < ∞. Fix *M* ≥ 1, and suppose that for every λ > 0 only finitely many pairs of λ-marked indices lie at index distance ≤ *M*. Then

$$
\liminf_{N\to\infty}\frac{T(N)}{\log N}\ \ge\ \frac{M+1}{\log\Lambda^*},
$$

and the constant is attained. The same conclusion holds under the weaker hypothesis that, for every λ > 0, such pairs number *o*(*m*) among *j* ≤ *m*.

*Proof.* Fix λ > 0 and δ > 0. For large *j*, *t*<sub>*j*+1</sub>/*t*<sub>*j*</sub> ≤ Λ<sup>\*</sup> + δ. A λ-marked index *j* ≤ *m* either has its next λ-marked index within distance *M*, or it does not. There are *o*(*m*) of the first kind, and at most *m*/(*M*+1) + 1 of the second. So log *t*<sub>*m*+1</sub> ≤ (*m*/(*M*+1) + *o*(*m*)) log(Λ<sup>\*</sup> + δ) + *m* log(1+λ) + O<sub>λ,δ</sub>(1). Let *m* → ∞, then λ, δ → 0. Finally use *T*(*N*) = *m* on (*t*<sub>*m*</sub>, *t*<sub>*m*+1</sub>]. ∎

*Sharpness.* **`Paper proof`.** Take one gap ⌈*t*/2⌉ followed by *M* unit gaps, repeated. The marked changes are exactly every (*M*+1)-th change, for every λ ≤ 1/2, and there are none for λ > 1/2. Here Λ<sup>\*</sup> = 3/2 and *T*(*N*) ∼ (*M*+1) log *N*/log(3/2).

**`Finite certificate`** (section C). For *M* + 1 ∈ {2, 3, 4, 6} there are respectively 33, 46, 57 and 79 changes below 3000, and consecutive late marks lie at index distance exactly *M* + 1.

**Long/short control and the remaining gap.** **`Paper proof`.** Alternate a gap ⌈*t*/2⌉ with a unit gap. No two adjacent changes are both marked, but the marked share is 1/2 and *T*(*N*) ∼ 2 log *N*/log(3/2). This is still logarithmic, so OB-15 fails for this stream. Adjacent-pair exclusion therefore yields at most liminf *T*(*N*)/log *N* ≥ 2/log Λ<sup>\*</sup>, and nothing more follows from it. For *e* that bound is 2/log 2 by Proposition 2.3, compared with GF-464's 1/log 2. To reach OB-15, Corollary 3.3 needs *every* *M*, equivalently every density ρ, with *M* = ⌈4/ρ⌉. **`Finite certificate`:** below 3000 there are 33 changes, 0 adjacent ¼-marked late pairs and 8 marked late changes out of 17.

## 7. Direction (4): factorial integers and the information-equivalence barrier

Put *A*<sub>0</sub> = 1 and *A*<sub>*s*</sub> = *sA*<sub>*s*−1</sub> + 1, so *A*<sub>*s*</sub> = Σ<sub>*i*≤*s*</sub> *s*!/*i*!. Put τ<sub>*s*</sub> = *s*!*e* − *A*<sub>*s*</sub> and *N*<sub>*s*</sub> = *qA*<sub>*s*</sub> − *Ps*!.

**Lemma 7.1.** **`Paper proof`.** The following hold for every *s* ≥ 0:

- τ<sub>*s*</sub> ∈ (1/(*s*+1), 1/*s*) for *s* ≥ 1;
- *N*<sub>*s*</sub> = *s*!*R* − *q*τ<sub>*s*</sub>;
- *N*<sub>0</sub> = *q* − *P* and *N*<sub>*s*+1</sub> = (*s*+1)*N*<sub>*s*</sub> + *q*;
- *N*<sub>*s*</sub> ≡ *qA*<sub>*s*</sub> (mod *s*!).

If *R* < 0 then |*N*<sub>*s*</sub>| > *q*/(*s*+1) for all *s* ≥ 1. If *R* > 0, then *N*<sub>*s*</sub> is strictly increasing in *s*, because *s*!*R* is nondecreasing and τ<sub>*s*</sub> is decreasing. Since *N*<sub>0</sub> < 0, *N*<sub>*s*</sub> is negative up to some index *s*<sup>\*</sup> and nonnegative afterwards. Then |*N*<sub>*s*<sup>\*</sup></sub>| ≤ *q*/(*s*<sup>\*</sup>+1), with equality exactly when *N*<sub>*s*<sup>\*</sup>+1</sub> = 0. Equality occurs: at the first binary change, *t*<sub>1</sub> = 1 and *P*<sub>1</sub>/*q*<sub>1</sub> = 5/2 = *A*<sub>2</sub>/2!, so *N*<sub>2</sub> = 0 and |*N*<sub>1</sub>| = 1 = *q*<sub>1</sub>/2. The verifier checks the strict inequality only at strict crossings, where *N*<sub>*s*</sub> < 0 < *N*<sub>*s*+1</sub>.

**Theorem 7.2** (factorial windows are exact re-encodings). **`Paper proof`.** Fix *q* ≥ 1, *s* ≥ 0 and an interval *I* of length < 1.

- *P* ↦ *N*<sub>*s*</sub>(*P*) is a bijection from ℤ onto *qA*<sub>*s*</sub> + *s*!ℤ.
- *qe* − *P* ∈ *I* iff *N*<sub>*s*</sub>(*P*) ∈ *s*!*I* − *q*τ<sub>*s*</sub>.

Now take the literal band *I*<sub>*j*</sub> = σ<sub>*j*</sub>(*w*<sub>*j*</sub>*b*<sup>−*g*<sub>*j*</sub>−1</sup>, *w*<sub>*j*</sub>*b*<sup>−*g*<sub>*j*</sub></sup>). For every *s*, the window *s*!*I*<sub>*j*</sub> − *q*<sub>*j*</sub>τ<sub>*s*</sub> contains exactly one integer of the class *q*<sub>*j*</sub>*A*<sub>*s*</sub> + *s*!ℤ, namely *N*<sub>*s*</sub>(*P*<sub>*j*</sub>).

Hence every constraint obtainable from the factorial integers is equivalent to the band condition on *R*<sub>*j*</sub>. This includes their sizes, signs, crossings near the balanced height *s*!·*s* ≈ *b*<sup>*t*+*g*</sup>, and residues modulo every prime power dividing *s*!. Those residues are fixed by *q*<sub>*j*</sub> alone.

*Proof.* *R* = (*N*<sub>*s*</sub> + *q*τ<sub>*s*</sub>)/*s*!. Uniqueness holds because *I* has length < 1. ∎

**`Finite certificate`** (section F). Over 220 binary changes:

- the recurrence, the residues at *s* ∈ {1, 2, 5, 17, 60, 200, 420} and the certified bounds on τ<sub>*s*</sub> for *s* ≤ 420 hold;
- 110 negative-orientation floors hold;
- in 880 windows (*s* ∈ {3, 30, 150, 420}), exactly one admissible integer is found, equal to *N*<sub>*s*</sub>(*P*<sub>*j*</sub>), using an outer enclosure of τ<sub>*s*</sub>;
- 3 sign crossings have |*N*<sub>*s*</sub>| < *q*/(8(*s*+1)) (a finite measurement).

**Proposition 7.3** (Padé boxes equal bands up to O(log<sub>*b*</sub> *k*) digits). **`Paper proof`.** Let Box<sub>*k*</sub>(*t*, *g*) be the set of (α, β) with |α| < (4*k*+4)(*b*−1)*b*<sup>(*t*−*g*)/2</sup> and |β| < 3(*b*−1)*b*<sup>(*t*−*g*)/2</sup>, where *k* is balanced for (*t*, *g*).

- The literal band implies that the coordinates lie in the box (Theorem 4.1).
- Conversely, if the *k*-coordinates of (*q*, *P*) lie in the box, then |*qe* − *P*| < (4*k*+5)(*b*−1)*b*<sup>−*g*</sup>. When this is < 1/2, the run beginning at *t*+1 has length > *g* − 1 − log<sub>*b*</sub>((4*k*+5)(*b*−1)), by Lemma 1.4.
- When 6(*b*−1)(4*k*+3) < *b*<sup>*g*</sup>, β is the centered residue of −(−1)<sup>*k*</sup>*qE*<sub>*k*</sub> modulo *Q*<sub>*k*</sub>, and the box holds at most one admissible point.

*Proof.* Use |2*R*| ≤ |α||ε<sub>*k*</sub>| + |β||ε<sub>*k*+1</sub>| with the bounds of §0. For the residue, β ≡ −(−1)<sup>*k*</sup>*qE*<sub>*k*</sub> (mod *Q*<sub>*k*</sub>) and *Q*<sub>*k*</sub> > *b*<sup>(*t*+*g*)/2</sup>/(4*k*+3). ∎

**Theorem 7.4** (information equivalence, the barrier). **`Paper proof`.** Directions (1), (2) and (4), applied to finitely many literal changes, produce only constraints of three kinds:

- algebraic identities that hold for every real number with the same finite digit pattern (Proposition 5.3(4));
- the band conditions themselves (Theorem 7.2, exactly);
- the band conditions up to log<sub>*b*</sub>((4*k*+5)(*b*−1)) + 1 digits (Proposition 7.3).

Each run pattern on positions 1, …, *v* is realized by an open interval of reals, its cylinder. Each constraint of the first kind is satisfied by every real in the cylinder. Each constraint of the other two kinds is equivalent to *e* lying in the cylinder, up to O(log<sub>*b*</sub> *k*) digits. These constraints alone therefore cannot exclude a marked pair or cluster. Exclusion needs a property that distinguishes *e* from the other points of the cylinder, such as an independent theorem on the residues of §10.

**`Finite certificate`** (hybrid control, section C). The stream copies *e*'s first 400 bits and then continues with geometric runs (λ = 1/2). It satisfies every internal identity: odd numerators, unit alternating corrections, the integer form of Lemma 1.1(1), and the sparse and cross relations. Measured against *e*'s Padé columns, its coordinates stay inside Box<sub>*k*</sub> up to the change (*t*, *g*) = (399, 1). They first leave the box at (*t*, *g*, *k*) = (400, 200, 48), the first run that extends past the copied prefix. The box separates the stream from *e* exactly where their digits differ, and no earlier.

**Comparison with BA-290 and BA-292.**

- BA-290(2) shows that the first-hit band contains an integer carry for *K* ≥ 5.
- BA-292(1) shows that whole-band signed cutoffs reject only O(log log *N*) edges.
- Theorem 7.2 shows that the factorial integers *q*<sub>*j*</sub>*A*<sub>*s*</sub> − *P*<sub>*j*</sub>*s*! are a function of the numerator alone and a bijective re-encoding of its band. The brief's warning, "an argument which works for any numerator within the old admissible carry band has lost the new information", therefore applies to direction (4) **unconditionally**: the factorial series supplies no information beyond the band.

Direction (4), as posed, cannot pass BA-290 or BA-292. A new BA-type barrier would be appropriate. The registry is not edited here.

## 8. Direction (5), the stretch: μ<sub>\*</sub>(*e*;*b*) and *C*((*b*−1)*b*<sup>*n*</sup>)

**Lean link.** **`Paper proof`.** Corollary 1.5 identifies the Lean `muStar b e` with 1 + limsup *g*<sub>*j*</sub>/*t*<sub>*j*</sub>. Two Lean theorems then connect it to window deficits:

- [`muStar_eq_one_iff_moving_window`](../../NormalityChecker/Phase64MonicQuadraticAndWindows.lean#L643-L647) (**`Kernel-verified`**, prior work) states: `muStar b x = 1` iff `movingDeficit b x α β T / log_b T → ∞` for every 0 < α < β. So **μ<sub>\*</sub>(*e*;*b*) = 1 iff *g*<sub>*j*</sub> = *o*(*t*<sub>*j*</sub>)** iff all moving-window deficits are superlogarithmic.
- `moving_window_quantitative_liminf` (**`Kernel-verified`**, prior work), applied with μ = 2, gives liminf *W*(*T*)/log<sub>*b*</sub> *T* ≥ ⌈log<sub>2</sub>(β/α)⌉ − 1. Its hypothesis `MuStarLE b e 2` follows from Proposition 2.3 and Lemma 1.4 (**`Paper proof`**). Any μ<sub>\*</sub>(*e*;*b*) < 2 would replace log 2 by log μ.

**Known.** μ<sub>\*</sub>(*e*;*b*) ≤ 2 in every base. This is a **`Paper proof`** (Proposition 2.3) and is also classical. In binary it is also a **`Lean-supported paper proof`** through GF-476's *H*<sub>*n*</sub> < *n*.

**Corollary 8.1** (literal near-doubling sparsity in every base). **`Paper proof`**, using GF-550 (1) (a paper proof). For every base *b* ≥ 2, *X* ≥ 1 and *K* ≥ 0,

$$
\#\{j:\ t_j\le X,\ t_j-g_j\le K\}\ \ll_b\ (K+1)\,b^K\,(1+\log_2^*X).
$$

Consequently, for every ε > 0,

$$
\#\{j\le m:\ g_j\ge t_j-(1-\varepsilon)\log_b m\}=O_b\!\left(m^{1-\varepsilon}\log m\,\log^* m\right)=o(m).
$$

*Proof.*

- At most *K* + 1 changes have *g*<sub>*j*</sub> = 1 and *t*<sub>*j*</sub> ≤ *K* + 1.
- If *g*<sub>*j*</sub> ≥ 2, then *P*<sub>*j*</sub> is the nearest numerator of *q*<sub>*j*</sub>*e* (Corollary 1.3) and *b* ∤ *P*<sub>*j*</sub> (Lemma 1.1). So *n* = *t*<sub>*j*</sub> is a primitive hit of GF-550 (1) with *s* = *b* − 1, at threshold *U* = (*b*−1)<sup>2</sup>*b*<sup>*K*</sup>. Distinct *j* give distinct *n*.
- For the second display, take *X* = *t*<sub>*m*</sub>. Proposition 2.3 gives log<sup>\*</sup> *t*<sub>*m*</sub> ≤ log<sup>\*</sup> *m* + O(1). ∎

Literal changes are primitive automatically. The clean count of GF-550 (1) therefore transfers to them even in bases prime to 30, such as 7 and 11, where the unrestricted count is only O(log *X*). The corollary touches only an O(log *m*) layer below doubling, not λ-marked gaps with λ < 1.

**Status.** These three targets are **`Open`** in every base:

- μ<sub>\*</sub>(*e*;*b*) < 2, which is limsup *g*<sub>*j*</sub>/*t*<sub>*j*</sub> < 1;
- μ<sub>\*</sub>(*e*;*b*) = 1;
- *C*((*b*−1)*b*<sup>*n*</sup>) → ∞, which is *t*<sub>*j*</sub> − *g*<sub>*j*</sub> → ∞.

In binary, GF-489 and GF-503 (paper proofs) give *t*<sub>*j*</sub> − *g*<sub>*j*</sub> ≥ 8 eventually and liminf 2<sup>*n*</sup>‖2<sup>*n*</sup>*e*‖ ≥ 353/2. No bound growing with *t* is known.

**`Finite certificate`** (sections G and K; finite measurements only, no asymptotic content).

- Minimum *t* − *g* over changes with *t* ≥ 32: 30, 29, 31, 32 and 31 in bases 2, 3, 5, 7 and 10. No such change has *t* − *g* ≤ 16.
- Binary *e*, 2016 changes with *t* ≥ 16: 8 have *g* ≥ *t*/16, 1 has *g* ≥ *t*/8, and none has *g* ≥ *t*/4.
- The largest *g*/*t* over *t* ≥ 64 is 1/11.

## 9. Falsification: synthetic streams

Every control is a binary stream with alternating runs. Each one satisfies the internal identities: odd numerators, unit alternating corrections, the integer form of Lemma 1.1(1) and consecutive-change bookkeeping. **`Finite certificate`** (section C) for these identities at every computed change.

| Control | Construction | Changes < 3000 | max *g*/*t* (*t* ≥ 64) | min *t* − *g* | Cost bit lengths, *s* odd ≤ 15, 200 ≤ *n* ≤ 1200 |
|---|---|---|---|---|---|
| S1(1/2) | *g* = ⌈*t*/2⌉ | 19 | 47/93 | 46 | 105–113 |
| S1(3/4) | *g* = ⌈3*t*/4⌉ | 14 | 95/126 | 18 | 55–63 |
| S2 | ⌈*t*/2⌉ and 1, alternating | 33 | 46/91 | 45 | 104–111 |
| S3 | 2<sup>−8</sup> Σ<sub>*k*≥0</sub> 16<sup>−2<sup>*k*</sup></sup> | 20 | 341/344 | 9 | 9–16 |
| S4 | unit gaps, *g* = *t* − 8 at change index 2<sup>*i*</sup> | 719 | 1393/1401 | 8 | 8–16 |
| *e* | — | 2023 below 4096 | 1/11 | 30 (*t* ≥ 32) | 197–202 |

The last column is the bit length of min ⌊*C*(*s*2<sup>*n*</sup>)⌋. It is a finite measurement only. **`Finite certificate`:** all five controls satisfy *t*<sub>*j*+1</sub> ≤ 3*t*<sub>*j*</sub> for *t*<sub>*j*</sub> ≥ 8 in the computed range. **`Paper proof`:** each has Λ<sup>\*</sup> ≤ 2 by construction.

**Logical independence.** **`Paper proof`.**

- S1(λ) has μ<sub>\*</sub> = 1 + λ < 2 and *T*(*N*) ∼ log *N*/log(1+λ). So μ<sub>\*</sub> < 2 does not imply superlogarithmic transitions.
- S4 has *T*(*N*) ≍ *N*/log *N*, so it is superlogarithmic. Yet *g*/*t* → 1 and *t* − *g* = 8 infinitely often, so μ<sub>\*</sub> = 2 and liminf *C* < ∞. So superlogarithmic transitions do not imply μ<sub>\*</sub> < 2. S4 sits exactly at the binary run cap *t* − *g* ≥ 8 known for *e*.

**Badly approximable control.**

- **`External input`** (J. Shallit, Simple continued fractions for some irrational numbers, J. Number Theory 11 (1979), 209–217; the exact form of the theorem used should be rechecked against the paper). The numbers Σ<sub>*k*≥0</sub> *u*<sup>−2<sup>*k*</sup></sup> have bounded partial quotients for *u* = 2 and *u* = 16.
- **`Paper proof`.** Multiplication by 2<sup>−8</sup> preserves bad approximability, since *q*‖*qx*/256‖ ≥ *q*‖*qx*‖/256. So, **`Conditional`** on that input, S3 is badly approximable. All its fixed-centre costs are then bounded below, and μ(S3) = 2. Unconditionally, μ<sub>\*</sub>(S3; 2) = 2 and *T*(*N*) = O(log *N*).
- Conclusion (**`Conditional`** on the same input): μ = 2, even bounded partial quotients, together with positive fixed-centre floors, implies neither OB-15 nor μ<sub>\*</sub> < 2.
- **`Finite certificate`.** In the computed range the maximum partial quotient is 6 for *u* = 2 and 18 = *u* + 2 for *u* = 16. For S3 itself it is 3854 over 790 quotients. That figure is a finite measurement and does not test bad approximability.

**Which identities fail.** **`Paper proof`.**

- For every control, all identities of Lemmas 1.1, 3.4 and 5.1 and Proposition 5.2 hold. They are pure algebra on the control's own numerators.
- The only relations that fail are the *e*-specific size conditions: the Padé box, the factorial window and the half-integer remainder with respect to *e*'s columns. These fail at the first scale where the control's digits differ from *e*'s. The hybrid control locates that scale exactly at (400, 200, 48).
- The S2 and period controls quantify what adjacent-pair or fixed-*M* exclusion would leave (Proposition 6.1). A run-length restriction alone permits very sparse transitions (S1).

In base 3, many transitions do not identify a third digit. A stream of alternating 0-runs and 1-runs never uses 2.

## 10. Reduction to logarithmic orbits and the first unproved lines

**Proposition 10.1** (residue form of a long run). **`Paper proof`**, from Theorem 4.1 and Proposition 7.3. Take a literal change at *t* with balanced index *k* and 6(*b*−1)(4*k*+3) < *b*<sup>*g*</sup>. Then *g* ≥ *h* forces the centered residue *r*<sub>*k*</sub>(*t*) of −(−1)<sup>*k*</sup>(*b*−1)*b*<sup>*t*</sup>*E*<sub>*k*</sub> modulo *Q*<sub>*k*</sub> to satisfy |*r*<sub>*k*</sub>(*t*)| < 3(*b*−1)*b*<sup>(*t*−*h*)/2</sup>. Conversely, suppose such a residue occurs at an index *k* with *Q*<sub>*k*+1</sub> > *b*<sup>(*t*+*h*)/2</sup>, and α = (2*q* − β*Q*<sub>*k*+1</sub>)/*Q*<sub>*k*</sub> satisfies |α| < (4*k*+4)(*b*−1)*b*<sup>(*t*−*h*)/2</sup>. Then the run is longer than *h* − 1 − log<sub>*b*</sub>((4*k*+5)(*b*−1)) (Proposition 7.3). For fixed *k*, the changes whose balanced index is *k* have *t*<sub>*j*+1</sub> ∈ [2 log<sub>*b*</sub> *Q*<sub>*k*</sub>, 2 log<sub>*b*</sub> *Q*<sub>*k*+1</sub>). So their starts lie in an interval of O(log *Q*<sub>*k*</sub>) consecutive exponents.

So λ-marked changes are, up to O(log *k*) digits, abnormally small elements of the short orbit segment {(*b*−1)*b*<sup>*u*</sup>*E*<sub>*k*</sub> mod *Q*<sub>*k*</sub>}, taken over a logarithmic window of *u*.

**Remark 10.2** (why the orbit form is out of reach). **`Open`**, a heuristic remark and not a theorem. Equidistribution and sum-product bounds for multiplicative orbits modulo *Q* need orbit length at least *Q*<sup>δ</sup>. The segments here have length O(log *Q*<sub>*k*</sub>). Every direction in §§4–7 reduces to these segments or to equivalent bit-run statements about *Q*<sub>*k*</sub> (Proposition 5.2).

**First unproved line for OB-15.** **`Open`.** By Proposition 2.3, Theorem 2.1 and Corollary 3.3 it suffices to prove the following.

> **(L1)** For every λ > 0 and every *M* ≥ 1, the number of *j* ≤ *m* such that *j* and some *j*′ ∈ (*j*, *j*+*M*] are both λ-marked is *o*(*m*).

Already the weakest instance is unproved: *M* = 1 with a single fixed λ ∈ (0, 1). If that instance were proved for every λ, it would give only liminf *T*(*N*)/log *N* ≥ 2/log 2 (Proposition 6.1). For λ > √2 − 1 the instance is equivalent, by Proposition 5.2, to the sparsity of long equal-bit runs at prescribed places of the Padé denominators *Q*<sub>*k*</sub>. For smaller λ it is the logarithmic-orbit statement of Proposition 10.1 at two consecutive starts.

**First unproved line for μ<sub>\*</sub>(*e*;*b*) < 2.** **`Open`.**

> **(L2)** There is δ > 0 with *t*<sub>*j*</sub> − *g*<sub>*j*</sub> ≥ δ*t*<sub>*j*</sub> for all large *j*.

Equivalently, by Proposition 10.1, the centered residues of (*b*−1)*b*<sup>*t*</sup>*E*<sub>*k*</sub> modulo *Q*<sub>*k*</sub> at the balanced index exceed *b*<sup>δ*t*/2</sup>/O(*k*). Only *t*<sub>*j*</sub> − *g*<sub>*j*</sub> ≥ −O(log *t*<sub>*j*</sub>) is known in every base, and *t*<sub>*j*</sub> − *g*<sub>*j*</sub> ≥ 8 eventually in binary.

**First unproved line for *C*((*b*−1)*b*<sup>*n*</sup>) → ∞.** **`Open`.**

> **(L3)** *t*<sub>*j*</sub> − *g*<sub>*j*</sub> → ∞.

Corollary 8.1 shows that the exceptions at each fixed level *K* number at most O<sub>*b*</sub>((*K*+1)*b*<sup>*K*</sup>(1 + log<sup>\*</sup> *X*)).

**Smallest serious falsification attempt.** **`Finite certificate`.** The hybrid control of §7 shows that no internal identity separates a synthetic stream from *e*. Only *e*'s own Padé columns do, and only at the first scale where the digits differ.

## 11. Reproduction

```
python -I -B scripts/phase65_w1_e3a_euler_literal_opus.py
python -I -B -O scripts/phase65_w1_e3a_euler_literal_opus.py
```

**Implementation.**

- The script uses only `int` and `fractions.Fraction` from the standard library.
- An embedded AST guard runs before any computation. It rejects float and complex literals, constructors and attributes, true division (`ast.Div`), `assert` statements, and any import other than `ast`, `sys` and `fractions`.
- Every check raises `ArithmeticError` on failure, so `-O` cannot skip a check.
- The constant *e* is enclosed as *A*/*B* < *e* < (*A*+1)/*B* with *B* = 1100! (9534 bits), by binary splitting.
- Output is written as ASCII with LF line endings.
- The guard was mutation-tested: a float literal, a true division, an `assert`, `float(…)` and a complex literal each made the script exit 1 with the corresponding message.

**Results.**

| Item | Value |
|---|---|
| Exit code | 0 under both commands |
| stderr | empty under both commands |
| stdout | 5002 bytes and 51 lines, byte-identical under both commands |
| stdout SHA-256 | `6f39563cf2f784ede6cd7962ed230132d9d19d113cc59787e976de4680c757b6` |
| Source SHA-256 | `ed055719cf391403ff8fc8df3d4f037d6e7a6a3cc8b8d88b90f1c7a4209e4448` |
| Source size | 810 lines, 0 CR bytes |
| Exact checks | 1,107,959 (`TOTAL exact checks 1107959`) |
| Windows run | CPython 3.13.13, about 16 s per mode |
| Hail (Linux) replay | CPython 3.14.4; same source hash, exit 0, empty stderr, same stdout SHA-256 under both commands |

The verifier sections correspond to this note as follows: P to §0; L, S and T to §§1–2; V to §3; D to §4; X to §5; F to §7; C to §§6, 7 and 9; G and K to §8.

Cross-model AI review is internal review and is not independent human peer review. Finite computations above do not change any benchmark status. (Minor finding M1 and prose Nits N2–N3 from `r1-e3a-euler-literal-review-grok.md` have been incorporated into this note without altering the verified script; Grok also noted that `Q_{k+2} >= 7 Q_{k+1}` upgrades Theorem 4.2's universal floor from 6/7 to 7/8.)
