# Phase 64 Wave I: Team W (protected independent team, Opus). Appendix D, the exact parity threshold

**Branch** `research/phase-64-classical-digit-laws` · **base** `eb07a77d` · **companion script** [`scripts/phase64_w1_w_parity_opus.py`](../../scripts/phase64_w1_w_parity_opus.py)

**Scope.** This is an independent check of Appendix D of the Phase 64 brief. Every assertion in D1–D3 was re-derived from scratch. No Markov restriction was assumed, and arbitrary atoms were allowed. The sources read were `notes/phase62/w1-e-wildcard-neon.md` (GF-541, Theorem 1B) and `notes/phase63/w1-w-wildcard-neon.md` §3 (GF-546, Theorems 3A–3D). The work is a cross-model internal review. **It is not independent human peer review.** No classical constant is involved, so no benchmark status changes.

## Verdict

| Item | Verdict | Evidence label |
|---|---|---|
| D1: upper bound *p* ≤ (*b*−2)/(2(*b*−1)) for every *T*<sub>*b*</sub>-invariant Borel probability measure, atoms included | **Correct.** The proof uses only half-open prefix intervals inside one digit cell, half-open preimages and *M* ≥ 0, so no endpoint or atom convention enters. The negative-contrast proof via [0, *u*) is also correct and needs no reflection. | Paper proof (re-derived). Finite certificate for the arithmetic (§3 of the script). |
| D2: Banach construction attaining *P* = (*m*−1)/(2*m*−1) for *b* = 2*m* ≥ 4 | **Correct in every step.** Knot order 0 < *c*/*b* < *L* < *c* < 1−*d* < 1 is strict for all *m* ≥ 2. The slopes of *E* are exactly (*b*−1)/*m*, 1, (*m*+1)/*m*, 2. All three window inequalities, gluing, cone preservation, the 2/*b* contraction, invariance, cell masses, *D* = *d* and all intermediate contrasts hold. | Paper proof (re-derived). Finite certificate: the whole state polygon, every even *b* in 4…256, plus exact piecewise-linear iterates for *b* = 4, 6, 8, 10, 12. |
| **Conclusion** | **Π<sub>crit</sub>(*b*) = (*b*−2)/(2(*b*−1)) for every even *b* ≥ 2.** The supremum is attained: it is a maximum. *b* = 2 gives 0. | Paper proof. |
| D3: computable irrational witness along **all** prefixes | **Correct, with one repair to the approximation step.** A routing lemma gives exact balance with nonnegative corrections, which replaces "elimination". Irrationality follows from the atomless limit, so no inserted zero runs are needed. | Paper proof. Finite certificate for the Eulerian words (*b* = 4, *r* = 2, 3; *b* = 6, *r* = 2) and a 260,700-digit two-stage prefix. |
| Extra properties of the extremal measure μ\* | Hölder modulus with exponent 1 − log<sub>*b*</sub> 2. μ\* is **not of full support**: μ\*[*k*, *b*−1] = 0 for odd *k* < *b*−1. For *b* = 4, μ\* is **rigorously not one-step Markov**. *M*\*(*b*<sup>−*n*</sup>) = *c* *b*<sup>−*n*</sup>. | Paper proof plus a finite certificate (interval enclosures). |
| Frontier beyond *P* (new) | *D*<sub>min</sub> is convex. With δ = \|Π\| − *P*, the excess η = *D*<sub>min</sub> − \|Π\|/*b* satisfies Φ<sup>−1</sup>(δ) ≤ η ≤ δ(2*m*−1)/(2*m*(2*m*²−2*m*+1)) for *P* < \|Π\| < 2*P*. The lower bound is of order δ/log(1/δ) and the upper bound is linear. **The exact order is open.** | Paper proof. Finite certificate: the upper construction is checked on its whole polygon at 21 sample points. |
| One-step Markov ceiling | Necessary equality-case conditions are derived exactly. Numerical exploration (floating point, heuristic, **not** a certificate): a warm-started continuation from the Phase 63 1/7 matrix keeps the grid excess at the 10<sup>−15</sup> level up to Π ≈ 0.303 in base 4, far beyond 1/7. It finds no Markov measure at Π ≥ 0.313; the excess is 4.0·10<sup>−4</sup> at 1/3. This suggests a Markov ceiling in roughly [0.30, 0.31] for *b* = 4, strictly below *P*(4) = 1/3. | Open. Numerical exploration only. |
| Lean 4 | D1 is feasible in Phase 64 (about 400 lines). The algebraic core of D2 is feasible in Phase 64. The full measure-theoretic D2 is better left to a later phase. | Assessment. |

No counterexample to any assertion of Appendix D was found. The brief's arithmetic needs no correction. The single substantive repair is to how D3 produces exactly balanced rational flows (§3.2).

---

## 0. Notation and conventions

Let *b* = 2*m* be even and *T*(*y*) = {*by*} on [0, 1). Digit cells are *C*<sub>*k*</sub> = [*k*/*b*, (*k*+1)/*b*). Let μ be a *T*-invariant Borel probability measure on [0, 1), with arbitrary atoms allowed. Define

```math
\Pi(\mu)=\sum_{k=0}^{b-1}(-1)^k\,\mu(C_k),\qquad
D(\mu)=\sup_{0\le s<t\le 1}\bigl|\mu([s,t))-(t-s)\bigr| .
```

Set *M*(*u*) = μ([1−*u*, 1)) and *N*(*u*) = μ([0, *u*)) for *u* ∈ [0, 1]. Also

```math
P=\frac{m-1}{2m-1}=\frac{b-2}{2(b-1)},\qquad c=1-P=\frac{m}{b-1},\qquad d=\frac{P}{b},\qquad L=P-d=\frac{m-1}{2m}.
```

Two facts are used throughout.

* **Preimage of a tail.** The preimage of [1−*u*, 1) under *T* is the disjoint union over *k* of [(*k*+1−*u*)/*b*, (*k*+1)/*b*). Each piece is the half-open final segment of *C*<sub>*k*</sub> of length *u*/*b*. This holds exactly because *Ty* = *by* − *k* on the half-open cell *C*<sub>*k*</sub>.
* **Preimage of a head.** The preimage of [0, *u*) is the disjoint union over *k* of [*k*/*b*, (*k*+*u*)/*b*).

---

## 1. D1: the upper bound, atoms included

**Theorem 1 (D1).** Let μ be any *T*<sub>*b*</sub>-invariant Borel probability measure, *b* = 2*m* ≥ 2. Then *D*(μ) ≥ \|Π(μ)\|/*b*. If *D*(μ) = \|Π(μ)\|/*b*, then \|Π(μ)\| ≤ *P*.

*Proof.* Let *e*<sub>*k*</sub> = μ(*C*<sub>*k*</sub>) − 1/*b*. Then Σ*e*<sub>*k*</sub> = 0 and Σ(−1)<sup>*k*</sup>*e*<sub>*k*</sub> = Π, so the even errors sum to Π/2. With *m* even cells, some cell error is at least Π/(2*m*) = Π/*b*. Each cell is a half-open interval, so *D* ≥ \|Π\|/*b*.

**Positive contrast, Π = *p* > 0, *D* = *p*/*b*.** Every even error is at most *p*/*b* and the even errors sum to *mp*/*b*. Hence each even cell has mass exactly (1+*p*)/*b*. Symmetrically, each odd cell has mass (1−*p*)/*b*.

Fix an even *k* and *u* ∈ [0, 1]. Split *C*<sub>*k*</sub> into the prefix [*k*/*b*, (*k*+1−*u*)/*b*) and the final segment [(*k*+1−*u*)/*b*, (*k*+1)/*b*). Both are half-open and they are disjoint. The prefix has mass at most (1−*u*)/*b* + *p*/*b* by the definition of *D*. So the final segment has mass at least (1+*p*)/*b* − (1−*u*)/*b* − *p*/*b* = *u*/*b*.

The final segment of the last cell *C*<sub>*b*−1</sub> is exactly [1−*u*/*b*, 1), with mass *M*(*u*/*b*). The other odd final segments have mass at least 0. Invariance and the tail preimage formula then give

```math
M(u)=\mu\bigl(T^{-1}[1-u,1)\bigr)\ \ge\ \frac{m\,u}{b}+M\!\left(\frac{u}{b}\right)\qquad(0\le u\le1).
```

Iterating *n* times gives *M*(*u*) ≥ (*mu*/*b*)(1 + *b*<sup>−1</sup> + ⋯ + *b*<sup>−(*n*−1)</sup>) + *M*(*u* *b*<sup>−*n*</sup>). Drop the last term, which is nonnegative, and let *n* → ∞. This gives *M*(*u*) ≥ *mu*/(*b*−1). At *u* = 1/*b*, *M*(1/*b*) = μ(*C*<sub>*b*−1</sub>) = (1−*p*)/*b*. So 1 − *p* ≥ *m*/(*b*−1) = *c*, which is *p* ≤ *P*.

**Negative contrast, Π = −*p* < 0.** Now odd cells have mass (1+*p*)/*b* and even cells (1−*p*)/*b*. For odd *k*, the initial segment [*k*/*b*, (*k*+*u*)/*b*) equals *C*<sub>*k*</sub> minus the half-open suffix [(*k*+*u*)/*b*, (*k*+1)/*b*). That suffix has mass at most (1−*u*)/*b* + *p*/*b*, so the initial segment has mass at least *u*/*b*. The initial segment of *C*<sub>0</sub> is [0, *u*/*b*), with mass *N*(*u*/*b*). The head preimage formula gives *N*(*u*) ≥ *mu*/*b* + *N*(*u*/*b*), hence *N*(*u*) ≥ *mu*/(*b*−1). At *u* = 1/*b* this gives (1−*p*)/*b* ≥ *m*/(*b*(*b*−1)) as before. ∎

**Remarks on endpoints and atoms (checked line by line).**

1. The only sets measured are half-open cells, half-open prefixes and suffixes inside a single cell, and half-open preimages. Every decomposition is a disjoint union of half-open intervals, so an atom at *k*/*b*, at (*k*+1−*u*)/*b* or at 1−*u* is counted exactly once on each side.
2. The hypothesis is used only in the weak form "every half-open interval inside one cell has error ≤ *p*/*b*". Any convention that also admits closed, open or wrap-around circle intervals gives a sup at least as large. So the theorem holds verbatim for every such convention.
3. The negative case never applies *t* ↦ 1−*t*. That is necessary: the reflection does not preserve [0, 1) (it fixes 0 on the circle) and need not negate Π when atoms sit at *b*-adic points. The Phase 63 3A proof makes the same observation for *b* = 2.
4. For *b* = 2 (*m* = 1), the bound gives *p* ≤ 0. Lebesgue measure realizes Π = 0 with *D* = 0, so Π<sub>crit</sub>(2) = 0, consistent with Phase 63 3A.

**Corollary 1.1 (equality structure at *p* = *P*).** If Π = *P* and *D* = *P*/*b*, every inequality in the chain is an equality at *u* = *b*<sup>−*n*</sup>. In particular:

* *M*(*b*<sup>−*n*</sup>) = *c* *b*<sup>−*n*</sup> for all *n* ≥ 1;
* every even-cell final segment of length *b*<sup>−*n*−1</sup> has mass exactly *b*<sup>−*n*−1</sup>;
* μ[*k*, *b*−1] = 0 for every odd *k* < *b*−1. (Here and below, a bracketed word denotes its *b*-adic cylinder.)

For a one-step Markov measure with positive stationary vector, this forces

```math
T_{b-1,b-1}=\frac1b,\qquad T_{k,b-1}=0\ (k\text{ odd},\ k<b-1),\qquad T_{k,b-1}=\frac{1}{b(1+P)}\ (k\text{ even}).
```

The column balance of these values is consistent; the script checks it exactly for every even *b* in 4…256.

---

## 2. D2: the construction attaining *P*

Assume *m* ≥ 2. Define, on *z* ∈ [0, 1],

```math
A(z)=\min(z,c),\qquad O(z)=\min\bigl(c,(z-L)_+\bigr),\qquad E(z)=\frac{bz-A(z)-(m-1)O(z)}{m}.
```

### 2.1 Knots and slopes (all verified)

The following hold, each with a one-line proof.

* **The value of *L*.** *L* = *P*(1 − 1/*b*) = (*m*−1)/(2*m*).
* ***c*/*b* < *L*.** *c*/*b* = 1/(2(2*m*−1)), and *L* − *c*/*b* = (2*m*² − 4*m* + 1)/(2*m*(2*m*−1)). This is positive for every *m* ≥ 2 (the roots of 2*m*² − 4*m* + 1 are 1 ± 1/√2). It fails for *m* = 1, but then *P* = 0.
* ***L* < *c*.** *L* < 1/2 < *c*.
* ***c* < 1−*d*.** (1−*d*) − *c* = (2*m*−1)(*m*−1)/(2*m*(2*m*−1)), which is positive for *m* ≥ 2 and zero only for *m* = 1. So the question "is *c* ≤ 1−*d* for all *m* ≥ 2?" has the answer yes, strictly.
* ***L* + *c* = 1 − *d*.** Hence *O* reaches *c* exactly at *z* = 1−*d* ≤ 1, and *O*(1) = *c*.
* **Slopes.** *A* has slope 1 on [0, *c*] and 0 after. *O* has slope 0 on [0, *L*], 1 on [*L*, 1−*d*] and 0 after. On [0, *L*], [*L*, *c*], [*c*, 1−*d*], [1−*d*, 1], *E* therefore has slopes (*b*−1)/*m*, 1, (*m*+1)/*m*, 2. All lie in [1, 2], so *E* is nondecreasing and 2-Lipschitz, and *E*(*z*) − *z* is nondecreasing.
* **A general remark.** If *A* and *O* are any nondecreasing 1-Lipschitz functions, then *E*′ = (*b* − *A*′ − (*m*−1)*O*′)/*m* ∈ [1, 2] automatically. This is reused in §4.
* **End values.** *A*(1) = *O*(1) = *c* and *E*(1) = (2*m* − *mc*)/*m* = 2 − *c* = 1 + *P*. Also *A* + (*m*−1)*O* + *mE* = *bz* identically.

### 2.2 The three window inequalities

The state set is *z* ∈ [max(*cu*, *u*−*d*), *u*], *u* ∈ [0, 1].

* ***cu* ≤ *A*(*z*) ≤ *u*.** *A* ≤ *z* ≤ *u*, and *A*(*z*) ≥ min(*cu*, *c*) = *cu*.
* ***u* − *P* ≤ *O*(*z*) ≤ *u*.** *O* ≤ (*z*−*L*)<sub>+</sub> ≤ *u*. Also *c* = 1 − *P* ≥ *u* − *P*, and *z* − *L* ≥ *u* − *d* − *L* = *u* − *P*.
* ***u* ≤ *E*(*z*) ≤ *u* + *P*.** *E*(*z*) − *z* ≤ *E*(1) − 1 = *P*. For the lower bound, on [0, *L*] we have *E*(*z*) = *z*/*c* (since *c* = *m*/(*b*−1)), so *E*(*z*) ≥ *u* whenever *z* ≥ *cu*. At *z* = *c*/*b* ≤ *L*, *E*(*z*) − *z* = (*c*/*b*)(*P*/*c*) = *d*. Since *E* − id is nondecreasing, *E*(*z*) − *z* ≥ *d* for *z* ≥ *c*/*b*, and then *E*(*z*) ≥ *u* − *d* + *d* = *u*. This matches the brief's (*m*−1)*c*/(*mb*) = *d* exactly.

The script also verifies all three windows, the sum identity and the later-branch cone by exact vertex enumeration of the polygon {0 ≤ *u* ≤ 1, max(*cu*, *u*−*d*) ≤ *z* ≤ *u*}, cut into convex strips at the *z*-knots. All functions involved are affine on each strip, so vertex checks are complete. This was done for every even *b* from 4 to 256: 1,905 vertex evaluations.

### 2.3 The operator

Number the branches *j* = 0, …, *b*−1 from the right, so branch *j* carries the digit *b*−1−*j*. Since *b* is even, that digit is odd exactly when *j* is even. Use *S*<sub>0</sub> = *A*, *S*<sub>*j*</sub> = *O* for even *j* > 0, and *S*<sub>*j*</sub> = *E* for odd *j*. Define

```math
(\mathcal T M)\!\left(\frac{j+u}{b}\right)=\frac{j-P\,(j\bmod 2)+S_j(M(u))}{b}.
```

The term *j* − *P*·(*j* mod 2) equals *b* times the total mass of the *j* cells to the right: digits *b*−1, …, *b*−*j*. Those cells alternate odd, even, … starting from odd.

* **Domain and gluing.** Take as domain the closed sup-norm subspace of *C*[0, 1] consisting of continuous nondecreasing functions *M* satisfying *M*(0) = 0, *M*(1) = 1, and max(*cu*, *u*−*d*) ≤ *M*(*u*) ≤ *u* on [0, 1] (which contains the identity). Since *M*(0) = 0 and *M*(1) = 1, the two branch formulas at *v* = (*j*+1)/*b* agree iff *S*<sub>*j*</sub>(1) = 1 − *P*·((*j*+1) mod 2) + *P*·(*j* mod 2). That is *c* for even *j* and 1+*P* for odd *j*, which is true. Also *S*<sub>*j*</sub>(0) = 0. At the ends, (𝒯*M*)(0) = 0 and (𝒯*M*)(1) = (*b*−1−*P*+1+*P*)/*b* = 1. All *b* − 1 junctions were checked exactly for every base.
* **Preservation.** On branch *j*, (𝒯*M*)(*v*) − *v* = (*S*<sub>*j*</sub>(*z*) − *u* − *P*(*j* mod 2))/*b*, which lies in [−*d*, 0] by §2.2. The cone *cv* holds on branch 0 by *A* ≥ *cu*. For *j* ≥ 1, *v* ≥ 1/*b*, and *v* − *d* ≥ *cv* ⇔ *vP* ≥ *P*/*b* ⇔ *v* ≥ 1/*b*. Continuity and monotonicity are clear.
* **Contraction.** \|𝒯*M* − 𝒯*M*′\| ≤ (2/*b*)\|*M* − *M*′\| ≤ ½. The space is closed in *C*[0, 1] and contains the identity. By Banach, there is a unique fixed point *M*\*, and \|𝒯<sup>*n*</sup>id − *M*\*\| ≤ (2/*b*)<sup>*n*</sup>*d* because both lie in [*u*−*d*, *u*].

### 2.4 The measure

Let μ\* be the Lebesgue–Stieltjes measure on [0, 1) with μ\*([1−*u*, 1)) = *M*\*(*u*). It is atomless because *M*\* is continuous.

* **Invariance.** μ\*(final *u*-segment of the branch-*j* cell) = *M*\*((*j*+*u*)/*b*) − *M*\*(*j*/*b*) = *S*<sub>*j*</sub>(*M*\*(*u*))/*b*. By the sum identity, μ\*(*T*<sup>−1</sup>[1−*u*, 1)) = *M*\*(*u*). Tails form a π-system generating the Borel σ-algebra of [0, 1), so μ\*∘*T*<sup>−1</sup> = μ\* by Dynkin.
* **Cell masses** are *S*<sub>*j*</sub>(1)/*b*: (1+*P*)/*b* on even digits and (1−*P*)/*b* on odd digits.
* **Discrepancy.** μ\*([*s*, *t*)) − (*t*−*s*) = *G*(1−*s*) − *G*(1−*t*) with *G* = *M*\* − id ∈ [−*d*, 0], so *D* ≤ *d*. The even cell *C*<sub>*b*−2</sub> has error exactly *d*, so *D*(μ\*) = *d* = *P*/*b*.
* **Intermediate contrasts.** μ<sub>*t*</sub> = (1−*t*)λ + *t*μ\* has Π = *tP* and *G*<sub>*t*</sub> = *tG*, so *D* = *tP*/*b*. Reflection *y* ↦ 1−*y* commutes with *T* off a countable, μ\*-null set. It swaps the parity of every digit (*d* ↦ *b*−1−*d*, *b* even) and preserves interval masses because the measure is atomless. So every Π ∈ [−*P*, *P*] is attained with *D* = \|Π\|/*b*.

**Theorem 2.** For every even *b* ≥ 2, Π<sub>crit</sub>(*b*) = max{\|Π(μ)\| : μ invariant, *D*(μ) = \|Π(μ)\|/*b*} = (*b*−2)/(2(*b*−1)). The value is 1/3, 2/5, 3/7 and 4/9 for *b* = 4, 6, 8, 10. This **improves** Phase 63 (1/7 for *b* = 4, 1/5 for *b* ≥ 6) to the D1 bound and **closes** the GF-541 open question.

### 2.5 Further properties of μ\* (new, proved)

1. **Hölder modulus.** If *v* and *v*′ lie in one closed *b*-adic interval of depth *k*, the branch formula gives \|*M*\*(*v*) − *M*\*(*v*′)\| ≤ (2/*b*)<sup>*k*</sup>. So every depth-*k* cylinder has μ\*-mass at most (2/*b*)<sup>*k*</sup>, and the distribution function is Hölder with exponent 1 − log<sub>*b*</sub> 2 ≥ ½.
2. **Not of full support.** *M*\*(1/*b*) = *c*/*b* ≤ *L*, so *O*(*M*\*(1/*b*)) = 0. Hence μ\*[*k*, *b*−1] = 0 for every odd *k* < *b*−1, as Corollary 1.1 says it must.
3. **Not one-step Markov (*b* = 4, rigorous).** Exact interval enclosures at depth *n* = 48 (error ≤ 2·2<sup>−48</sup>/12 per value) give

   ```math
   \mu^*[1,0,0]\,\mu^*[0]\approx 0.0043403 \qquad\text{but}\qquad \mu^*[1,0]\,\mu^*[0,0]\approx 0.0084635 .
   ```

   The intervals are disjoint (script §5). μ\* therefore depends on more than one digit of the future. The brief's description ("current cumulative probability on a tail") is accurate.
4. ***M*\*(*b*<sup>−*n*</sup>) = *c* *b*<sup>−*n*</sup>.** For example, μ\*[3, 3] = 1/24 for *b* = 4 (enclosure checked).

Ergodicity of μ\* and uniqueness of the extremal measure remain **open**. Convexity of *D* means an ergodic decomposition does not automatically yield extremal components.

---

## 3. D3: computable irrational witness along every prefix

**Theorem 3.** Let *b* = 2*m* ≥ 4 and let Π ∈ [−*P*, *P*] be computable. There is a computable irrational *x* ∈ (0, 1) such that, as *N* → ∞ along all *N*,

```math
\Pi_N(x;b)\to\Pi,\qquad D_N(x;b)\to\frac{|\Pi|}{b}.
```

In particular Π = ±*P* gives (Π, *D*) = (±(*b*−2)/(2(*b*−1)), (*b*−2)/(2*b*(*b*−1))).

### 3.1 The target is computable

Take ν = μ<sub>Π</sub> from §2.4. Its distribution function is computable. 𝒯<sup>*n*</sup>id is piecewise linear with rational knots and is evaluated exactly by an *n*-step recursion, with \|𝒯<sup>*n*</sup>id − *M*\*\| ≤ (2/*b*)<sup>*n*</sup>*d*. Mixture weights and reflection are computable from Π. So every cylinder mass ν[*w*] has computable rational enclosures.

### 3.2 Exactly balanced positive rational flows (repair of the brief's "elimination" step)

Fix *r* ≥ 2 and ε > 0. Use the order-(*r*−1) de Bruijn multigraph: vertices *A*<sup>*r*−1</sup> and edges *w* ∈ *A*<sup>*r*</sup>, where *A* = {0, …, *b*−1}.

1. Choose an integer *Q*<sub>0</sub>. Intersect each rational enclosure of ν[*w*] with [0, 1] first, and set *c*(*w*) = ⌊*Q*<sub>0</sub>ν̃[*w*]⌋ + 1, where ν̃ ∈ [0, 1] is the clipped enclosure midpoint within δ of ν[*w*]. Since ν̃ ≥ 0, the +1 "uniform flow" pad guarantees every count is ≥ 1.
2. Let ex(*v*) = in(*v*) − out(*v*). Then Σ<sub>*v*</sub> \|ex(*v*)\| ≤ 2*b*<sup>*r*</sup>(*Q*<sub>0</sub>δ + 2), because ν is shift-invariant.
3. Fix the root 0<sup>*r*−1</sup>. For every *v* ≠ root with ex(*v*) > 0, add ex(*v*) copies of the length-(*r*−1) path *v* → root obtained by shifting in zeros. For ex(*v*) < 0, add \|ex(*v*)\| copies of the path root → *v* obtained by shifting in the letters of *v*. Each path changes only the **net imbalance** of its start (adding 1 to out-degree) and its end (adding 1 to in-degree); every internal visit adds 1 to both in-degree and out-degree. Since Σex = 0, every vertex, including the root, is then balanced.
4. **All corrections are nonnegative integers**, so positivity is preserved. The ℓ<sup>1</sup> cost is at most (*r*−1)Σ\|ex\|. Hence ‖*c*/*Q* − ν\|<sub>*A*<sup>*r*</sup></sub>‖<sub>1</sub> = *O*(*r* *b*<sup>*r*</sup>(δ + 1/*Q*<sub>0</sub>)), which is below ε for *Q*<sub>0</sub> large and δ small.

The resulting multigraph is balanced and contains every edge, so it is strongly connected and Eulerian. Hierholzer's algorithm gives a cyclic word *W*<sub>*r*</sub> of length *Q*<sub>*r*</sub> = Σ*c*(*w*) in which every *w* ∈ *A*<sup>*r*</sup> occurs cyclically exactly *c*(*w*) times. Marginalizing gives, for every word *u* of length ℓ ≤ *r*,

```math
\left|\frac{\#_{\rm cyc}(u\text{ in }W_r)}{Q_r}-\nu[u]\right|\le\varepsilon_r .
```

The brief's "first mix in a small uniform flow, then approximate inside the rational balance equations by elimination" also works. However, it needs a separate argument that the eliminated solution stays positive. The routing lemma avoids that. The script carries out the construction for (*b*, *r*) = (4, 2), (4, 3) and (6, 2). It checks the balance, all counts ≥ 1, an exact Euler length and exact cyclic counts, and gives rigorous outward-rounded ℓ<sup>1</sup> upper bounds of 0.00291 (exact `35/12036`), 0.00190 (exact `135/71296`) and 0.00418 (exact `1133/271170`) against the enclosures of μ\*.

### 3.3 Stages, lookahead and all-prefix convergence

Take ε<sub>*r*</sub> = 1/*r*. Choose *R*<sub>*r*</sub> after computing *Q*<sub>*r*+1</sub> (the lookahead), so that both of the following hold:

```math
R_rQ_r\ \ge\ r\,T_{r-1}\qquad\text{and}\qquad T_r:=T_{r-1}+R_rQ_r\ \ge\ r\,Q_{r+1}.
```

Let ω = *W*<sub>2</sub><sup>*R*<sub>2</sub></sup> *W*<sub>3</sub><sup>*R*<sub>3</sub></sup> ⋯ and *x* = Σω<sub>*k*</sub>*b*<sup>−*k*−1</sup>.

Fix a word *u* of length ℓ and take *N* ∈ (*T*<sub>*r*−1</sub>, *T*<sub>*r*</sub>] with *r* > ℓ. Count the windows starting before *N*:

* the windows in stages ≤ *r*−2 number at most *T*<sub>*r*−2</sub> ≤ *T*<sub>*r*−1</sub>/(*r*−1);
* the windows in *W*<sub>*r*−1</sub><sup>*R*<sub>*r*−1</sub></sup> run through the cyclic windows *R*<sub>*r*−1</sub> times, up to ℓ boundary windows at the join;
* the windows in the complete copies of *W*<sub>*r*</sub> are counted the same way, again up to ℓ boundary windows;
* the remainder is less than *Q*<sub>*r*</sub> ≤ *T*<sub>*r*−1</sub>/(*r*−1).

Each interior window of a repetition is a cyclic window because the copies are contiguous. Therefore

```math
\left|\frac{\#\{n<N:\ \omega_{n+1}\cdots\omega_{n+\ell}=u\}}{N}-\nu[u]\right|
\le\frac{1}{r-1}+\frac{T_{r-2}+Q_r+2\ell}{T_{r-1}}\le\frac{3}{r-1}+\frac{2\ell}{T_{r-1}}\to0 .
```

### 3.4 Irrationality and greedy digits

If ω were eventually periodic, its empirical measures would converge to a periodic-orbit measure, which is atomic. They converge to the atomless ν, so ω is not eventually periodic. In particular it does not end in (*b*−1)<sup>∞</sup>. So *x* is irrational, its greedy digits are ω, and {*b*<sup>*n*</sup>*x*} ∈ [*a*/*b*<sup>ℓ</sup>, (*a*+1)/*b*<sup>ℓ</sup>) iff the next ℓ digits spell *a*. The brief's inserted zero runs are harmless but unnecessary.

### 3.5 Uniform convergence

Let *F*<sub>*N*</sub>(*t*) = μ<sub>*N*</sub>[0, *t*) and *F*(*t*) = ν[0, *t*). Both are monotone, and *F* is continuous with the Hölder modulus of §2.5 (preserved under mixture and reflection). Convergence on the depth-ℓ grid plus monotonicity gives

```math
\sup_t|F_N-F|\le\max_{\rm grid}|F_N-F|+\max_{|w|=\ell}\nu[w]\le o(1)+(2/b)^{\ell}.
```

Hence sup<sub>*t*</sub>\|*F*<sub>*N*</sub> − *F*\| → 0. Since *D*<sub>*N*</sub> and *D*(ν) are sup-differences of *F*<sub>*N*</sub> − id and *F* − id, \|*D*<sub>*N*</sub> − *D*(ν)\| ≤ 2 sup\|*F*<sub>*N*</sub> − *F*\| → 0, and Π<sub>*N*</sub> → Π(ν). Computability of *x* follows from §3.1–§3.3, because every quantity is computed exactly from rational enclosures. ∎

**Finite illustration (not a proof).** For *b* = 4, take *W*<sub>2</sub> (*Q* = 4,012) and *W*<sub>3</sub> (*Q* = 20,052) with *R*<sub>2</sub> = 15 and *R*<sub>3</sub> = 10, so *N* = 260,700. The prefix contrasts at the two stage ends are Π<sub>*T*<sub>2</sub></sub> ≈ 0.332004 and Π<sub>*N*</sub> ≈ 0.332566, against *P* = 1/3. These are finite measurements only.

---

## 4. The frontier beyond *P* (new)

Let *D*<sub>min</sub>(*p*) = inf{*D*(μ) : μ invariant, Π(μ) = *p*}. Assume even *b* = 2*m* ≥ 4 throughout §4 (for *b* = 2, replace Φ<sup>−1</sup> by its least generalized inverse). Write *p* = *P* + δ and η(δ) = *D*<sub>min</sub>(*P* + δ) − (*P* + δ)/*b*.

**Lemma 4.1 (convexity).** *D*(*t*μ + (1−*t*)μ′) ≤ *tD*(μ) + (1−*t*)*D*(μ′) because *D* is a sup of affine functionals, and Π is linear. So *D*<sub>min</sub> is convex. With §2, η(δ) = 0 on [−*P*, 0], and η(δ)/δ is nondecreasing for δ > 0. In particular the right derivative η′(0+) = lim<sub>δ→0+</sub> η(δ)/δ exists (equivalently the right derivative of *p* ↦ *D*<sub>min</sub>(*p*) − *p*/*b* at *p* = *P*).

**Theorem 4.2 (lower bound, all invariant measures, atoms allowed).** If Π(μ) = *P* + δ > *P* and *D*(μ) = Π/*b* + η, then δ ≤ Φ(η), where

```math
\Phi(\eta)=b(m-1)\,\eta+bm\sum_{n\ge1}\min\!\bigl(b^{-n-1},\eta\bigr).
```

Consequently η ≥ Φ<sup>−1</sup>(δ). Writing *H* = log<sub>*b*</sub>(1/δ), splitting at ⌊log<sub>*b*</sub>(1/*t*)⌋ yields Φ(*t*) = *bm* *t*(log<sub>*b*</sub>(1/*t*) + *O*<sub>*b*</sub>(1)) and hence the asymptotic inversion

```math
\Phi^{-1}(\delta)=\frac{\delta}{bm\bigl(H+\log_b H+O_b(1)\bigr)}\ \gg_b\ \frac{\delta}{\log(1/\delta)}\qquad(\delta\to 0+).
```

*Proof.* Each cell error is at most *D*, so each odd cell has mass at least 1/*b* − *D*. Therefore

```math
x_{b-1}=\mu(C_{b-1})\le\frac{1-p}{2}-(m-1)\Bigl(\frac1b-D\Bigr)=\frac{1-p}{b}+(m-1)\eta .
```

As in D1, each even final segment has mass at least (*x*<sub>*k*</sub> − (1−*u*)/*b* − *D*)<sub>+</sub>. Summing over even *k* and using Σ(*a*<sub>*i*</sub>)<sub>+</sub> ≥ (Σ*a*<sub>*i*</sub>)<sub>+</sub> together with Σ<sub>even</sub>*x*<sub>*k*</sub> = (1+*p*)/2 gives *M*(*u*) ≥ *m*(*u*/*b* − η)<sub>+</sub> + *M*(*u*/*b*). Chaining at *u* = 1/*b*:

```math
x_{b-1}\ge m\sum_{n\ge1}\bigl(b^{-n-1}-\eta\bigr)_+ .
```

Combining the two bounds and using *bm*/(*b*(*b*−1)) = *c* = 1 − *P* gives δ ≤ Φ(η). Negative Π is the mirror argument with heads. ∎

This recovers and sharpens the GF-541 δ/log(1/δ) excess as an explicit inverse function.

**Theorem 4.3 (upper bound: linear excess).** For *P* < *p* < 2*P*, set

```math
x=\frac{\delta}{bc-1},\qquad \alpha=\frac{x}{b}=\frac{(2m-1)\,\delta}{2m\,(2m^2-2m+1)},\qquad c'=1-p-x,\qquad g_1=\frac pb+\alpha .
```

Also set *L*′ = (*p* − (*b*−1)*x*)/(2(*m*−1)), and use *A* = min(*z*, 1−*p*), *O* = min(1−*p*, (*z*−*L*′)<sub>+</sub>) and *E* = (*bz* − *A* − (*m*−1)*O*)/*m*, with the operator of §2.3 and *P* replaced by *p*. This operator is a 2/*b*-contraction of the closed normalized subspace of continuous nondecreasing functions on [0, 1]

```math
\{M\in C[0,1]\text{ nondecreasing}:\ M(0)=0,\ M(1)=1,\ \max(c'u,\ u-g_1)\le M(u)\le u\}.
```

Its fixed point is an atomless invariant measure with Π = *p* and *D* ≤ *g*<sub>1</sub>. Hence

```math
\eta(\delta)\ \le\ \frac{(2m-1)\,\delta}{2m\,(2m^2-2m+1)}\qquad(0<\delta<P).
```

For example, this is 3δ/20 for *b* = 4, 5δ/78 for *b* = 6 and 9δ/410 for *b* = 10.

*Proof.* By the remark in §2.1, *E* is nondecreasing and 2-Lipschitz, with *E*(*z*) − *z* nondecreasing up to *E*(1) − 1 = *p*. The required windows are

* *u* − *p* − *bα* ≤ *A*, *O* ≤ *u*;
* *u* − *bα* ≤ *E* ≤ *u* + *p*;
* *A* ≥ *c*′*u*;
* (1 − *c*′)/*b* ≥ *g*<sub>1</sub> for the later branches (this holds with equality).

They follow as in §2.2, with four exact constraints:

* (a) *L*′ ≤ (*b*−1)*g*<sub>1</sub>;
* (b) *L*′*P*/*c* = *g*<sub>1</sub> − *bα*, which gives *E* ≥ *u* − *bα* for *z* ≥ *L*′ because *E*(*z*) − *z* ≥ *L*′(1/*c* − 1);
* (c) *L*′(1/*c*′ − 1/*c*) ≤ *x*, which gives *E* = *z*/*c* ≥ *u* − *bα* for *z* ≤ *L*′;
* (d) 0 < *L*′ < 1−*p* and *L*′ ≤ *p*, which give the knot order and *O*(1) = 1−*p*.

With *x* = δ/(*bc*−1), constraint (c) holds **with equality**, since it reduces to *c*(*p* − (*b*−1)*x*) = *P*(*c* − δ − *x*) ⇔ δ = *x*(*bc*−1). So *x* is the minimal value for this family. Constraints (a), (d) and *c*′ > 0 hold for all 0 < δ < *P*, using 2*m*² − 4*m* + 1 > 0 and *c*/(*bP*) = 1/(2(*m*−1)). Gluing and cell masses are as in §2.3 with *P* replaced by *p*. ∎

The script verifies each instance on the whole state polygon by vertex enumeration, at 21 points: *b* ∈ {4, 6, 10} and δ ∈ {10<sup>−1</sup>, 10<sup>−2</sup>, 10<sup>−3</sup>, 10<sup>−4</sup>, 10<sup>−6</sup>, *P*/2, 0.99*P*}. It also checks the closed form of α and the equality in (c) exactly. Sample windows (rounded strictly outward: lower bounds downward, upper bounds upward, with exact α):

| *b* | δ | certified lower bound on η | construction upper bound (exact α) |
|---|---|---|---|
| 4 | 10<sup>−2</sup> | 2.12·10<sup>−4</sup> | 1.50·10<sup>−3</sup> (`3/2000`) |
| 4 | 10<sup>−6</sup> | 9.60·10<sup>−9</sup> | 1.50·10<sup>−7</sup> (`3/20000000`) |
| 6 | 10<sup>−4</sup> | 7.26·10<sup>−7</sup> | 6.42·10<sup>−6</sup> (`1/156000`) |
| 10 | *P*/2 | 1.85·10<sup>−3</sup> | 4.88·10<sup>−3</sup> (`1/205`) |

**Open question 4.4.** Is η′(0+) > 0 (so that the excess is linear), is the order δ/log(1/δ), or does an intermediate order occur (which convexity alone allows)? By convexity η′(0+) is one number per base in [0, (2*m*−1)/(2*m*(2*m*²−2*m*+1))]. The lower-bound chain loses *mη* at each of about log<sub>*b*</sub>(1/η) scales. A matching construction would need the even-cell prefix error to equal *D* at about log(1/η) nested scales simultaneously. The specific window-constrained *z*-only family of Theorem 4.3 cannot do this (constraint (c) is tight at *x* = δ/(*bc*−1)).

---

## 5. One-step Markov ceiling versus the invariant-measure ceiling

The Phase 63 Markov constructions reach 1/7 (*b* = 4) and 1/5 (*b* ≥ 6). The full ceiling is *P*(*b*) (§2). μ\* is not one-step Markov for *b* = 4 (§2.5).

* **Exact necessary conditions.** Corollary 1.1 gives the equality-case conditions for a one-step Markov measure at Π = *P*. For *b* = 4 these are *T*<sub>33</sub> = 1/4, *T*<sub>13</sub> = 0 and *T*<sub>03</sub> = *T*<sub>23</sub> = 3/16.
* **Further conditions for *b* = 4.** Write λ<sub>*kj*</sub> = *p*<sub>*k*</sub>*T*<sub>*kj*</sub>/*p*<sub>*j*</sub>, and let *f*<sub>*k*</sub>(*s*) be *b* times the μ-mass of the final segment of *C*<sub>*k*</sub> of length *s*/*b*. The windows of §2.2 then also force λ<sub>02</sub>, λ<sub>22</sub> ≥ 1/4 and λ<sub>32</sub> ≥ 1/6. Separately, μ[0, ε) ≥ ε together with the odd-cell window near *s* = 1 forces λ<sub>30</sub> ≤ 1/6. No contradiction follows from these alone.
* **Numerical exploration (floating point, heuristic; NOT a certificate).** Fix the stationary vector and parametrize the joint law by Sinkhorn scaling. Estimate *D* on the depth-7 *b*-adic grid, which underestimates *D*. Then minimize the grid excess *D*<sub>7</sub> − Π/4.

  A first attempt used cold-start differential evolution. It is **unreliable**: it reported a positive excess even at Π = 1/7 and 1/5, where Phase 63 proved equality is attained. Its results are discarded.

  The second attempt starts from the Phase 63 matrix 1008·*M*<sub>4</sub> (grid excess 1.2·10<sup>−15</sup> at 1/7). It steps Π upward in 19 equal steps, using Nelder–Mead with 6 restarts per step:

  | Π | 0.1429 → 0.3033 (17 steps) | 0.3133 | 0.3233 | 0.3333 |
  |---|---|---|---|---|
  | best grid excess | ≤ 3·10<sup>−15</sup> (round-off) | 1.1·10<sup>−4</sup> | 2.6·10<sup>−4</sup> | 4.0·10<sup>−4</sup> |

  **Reading.** Two points are suggested, neither proved. First, one-step Markov measures appear to attain exact equality well beyond the Phase 63 value 1/7 in base 4, up to at least about 0.30. Grid equality is only a necessary condition, so a certificate is still needed, for example a Phase 63-style barrier cone. Second, they appear to fail strictly before *P*(4) = 1/3. A local optimizer cannot exclude a distant feasible region.

Status: **Open**, labelled as numerical exploration only. The numerics suggest a ceiling Π<sub>Markov</sub>(4) ∈ [0.30, 0.31], strictly below *P*(4) = 1/3. Both the lower value and the strict gap are unproved. A rigorous proof would need either a polynomial-optimization certificate on the depth-*k* grid constraints, or an analytic contradiction from the self-similar relation *f*<sub>3</sub>(σ/4) = *f*<sub>3</sub>(σ)/4 that the equality conditions force.

---

## 6. Lean 4 feasibility (assessment only; nothing below is kernel-verified)

* **D1 is feasible in Phase 64, at an estimated 300–500 lines.**
  * Ingredients: `MeasureTheory.Measure`, `IsProbabilityMeasure`, `MeasurePreserving (fun y => Int.fract (b*y))` on `Ico 0 1`, the half-open preimage identity via `Int.fract` lemmas and `measure_biUnion_finset`, and the even-cell prefix bound.
  * The chain can be stated for finite *n*: (1−*p*)/*b* ≥ (*m*/(*b*(*b*−1)))(1 − *b*<sup>−*n*</sup>) for all *n*. Then conclude with `le_of_forall_pos_le_add` and `tendsto_pow_atTop_nhds_zero_of_lt_one`.
  * Suggested split: a pure real-function lemma (`tail_chain`: *M* ≥ 0 and *M*(*u*) ≥ *au* + *M*(*u*/*b*) imply *M*(*u*) ≥ *aub*/(*b*−1)), plus the measure-theoretic preimage lemma.
* **The algebraic core of D2 is feasible in Phase 64.** This covers §2.1–§2.2 and §2.3 gluing and preservation: knot order, slopes, the three windows, the sum identity and gluing. Each is a `min`/`max` case split closed by `linarith` or `nlinarith`, given `2*m^2-4*m+1 > 0` for `m ≥ 2`. The same pattern serves §4.3.
* **The full D2 construction is a later-phase project**, estimated at 1,500–2,500 lines.
  * Components: the closed subset of `C(Icc 0 1, ℝ)` with the sup metric, `ContractingWith.fixedPoint` on a complete subtype, `StieltjesFunction.measure`, π-system uniqueness via `ext_of_generate_finite`, and invariance by the tail identity.
  * The cleanest path defines the operator on bounded functions on `Icc 0 1` and transports continuity and monotonicity as closed properties.
* **D3** (Eulerian tours, computability) is not recommended for formalization now.

---

## 7. Reproduction and receipts

```sh
python -I -B  scripts/phase64_w1_w_parity_opus.py
python -I -B -O scripts/phase64_w1_w_parity_opus.py
```

On Windows Python 3.13.13 (Anaconda, MSC v.1942 64-bit), both runs exited 0 with empty stderr and byte-identical stdout (CRLF on Windows; LF-normalized hashes recorded below; replayed on Hail in the final phase gate). The program runs in about 7 seconds. The run has 67 check families and 88,437 exact `Fraction` checks, and a zero-float AST audit runs first. No `assert` is used, so `-O` removes nothing. After the R1-W outward-rounding repair (`fmt_lo`/`fmt_hi` + exact fractions for `l1` and `alpha`, pre-repair hashes recorded in `r1-w-parity-review-astra.md`):

- Script SHA-256 (LF): `f392085e29515bbae5c0d0cccfb8a606bb09dafc24fb3d750673b9a85a3bd23a`
- Standard output SHA-256 (LF): `1c33b5bbd7745892d3e0ea0c06e51cb838ef61bb3e42c0e9254e3e4541b2f00b`

Section map: §1 knots/slopes for even *b* in 4…256 · §2 full-polygon windows · §3 D1 and equality identities · §4 exact piecewise-linear 𝒯<sup>*n*</sup>id (*b* = 4: 5 iterations, 2,109 knots; *b* = 6: 4; *b* = 8, 10, 12: 3), with gluing, bounds on all of [0, 1], the tail identity, cell masses, *D* = *d*, the 2/*b* contraction and 17,964 grid checks · §5 depth-48 enclosures and non-Markov proof · §6 routing, Euler words and witness prefix · §7 frontier windows.

The floating-point Markov exploration of §5 is not part of the certified script. Its numbers are reported as exploration only.

## 8. Evidence discipline and non-claims

* **Paper proofs here:** Theorems 1, 2, 3, 4.2 and 4.3, Corollary 1.1 and §2.5(1)(2)(4).
* **Finite certificates:** every script section, including §2.5(3) (non-Markov for *b* = 4) and §4 instances.
* **Open:** the exact order of η near *P*; the one-step Markov ceiling; ergodicity and uniqueness of μ\*.
* Nothing here concerns a classical constant. **No benchmark status changes.** No claim of historical priority is made.
* Cross-model review by this team is **not** independent human peer review.
