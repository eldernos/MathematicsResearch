# R1-E3a · Cross-provider review of the literal changes of *e* (Grok)

Reviewer R1-E3a-EulerLiteral-Grok, of Team E3a (W1-E3a-EulerLiteral, Opus 5.5). Audited files:

- `notes/phase65/w1-e3a-euler-literal-opus.md`
- `scripts/phase65_w1_e3a_euler_literal_opus.py`

This note is an internal cross-provider AI review. It is not independent human peer review. No benchmark status is changed. Finite digit counts below are finite measurements only.

## Verdict

**Accept with minor fixes.**

| Severity | Count |
|---|---|
| Critical | 0 |
| Major | 0 |
| Minor | 1 |
| Nit | 5 |

Theorems 4.1 and 4.2 survive hostile checking, including the constant 6/7 and the small-*k* edge. Theorem 7.4 survives: for every *s* ≥ 0 the literal window contains exactly one admissible factorial integer. The same holds for Propositions 5.3, 6.1 and 7.3, and for the μ<sub>\*</sub> identity with the (*b*−1) cancellation made explicit below.

The single minor item is an attribution sentence. It does not enter the proof of any stated theorem. The five nits are local repairs.

## Replay receipt

Host: Windows, CPython 3.13.13. Both audited files were hashed before and after the runs and were byte-identical.

| Check | Result |
|---|---|
| `python -I -B scripts/phase65_w1_e3a_euler_literal_opus.py` | exit 0, stderr empty |
| `python -I -B -O scripts/phase65_w1_e3a_euler_literal_opus.py` | exit 0, stderr empty |
| stdout | byte-identical across the two modes, 5002 bytes, 51 LF lines, 0 CR bytes |
| stdout SHA-256 | `6f39563cf2f784ede6cd7962ed230132d9d19d113cc59787e976de4680c757b6` |
| source SHA-256 | `ed055719cf391403ff8fc8df3d4f037d6e7a6a3cc8b8d88b90f1c7a4209e4448` |
| source size | 31676 bytes, 810 lines, 0 CR bytes |
| exact checks | `TOTAL exact checks 1107959` |
| independent AST | 0 `ast.Assert`, 0 `ast.Div`, 0 float or complex constants, names or attributes |

The stdout hash, source hash, byte count and check total match §11 of the audited note. Padé columns are certified through *k* ≤ 466, and the error test `bit(Q_k)+bit(Q_{k+1}) < bit(1100!)−64` holds at every such *k* (at *k* = 466 the sum of bit lengths is 8793, below 9470). This host was not a second Hail run. The stdout is deterministic and matches the Hail hash recorded in the note.

Every finite number quoted in the note matches this stdout, including the non-nearest counts and first failures, the sandwich and block-minimum counts, the 104824 averaging cases, the Δ<sub>*k*</sub> counts, the bit-length range −1 … 20 on 1981 binary changes, the shadow counts 12, 12 and 4, the factorial window count 880, the five controls, the period counts 33, 46, 57 and 79, the hybrid pair (399, 1) then (400, 200, 48), and the defect table 30, 29, 31, 32, 31.

## 1. Literal identities and the (*b*−1) cancellation

Lemma 1.1 is an identity on a constant block. If digits *t*+1 through *t*+*g* equal *a*, then

```math
F_{t+g}=b^g F_t+a(b^g-1)/(b-1),
```

and multiplying by *b*−1 and adding *a* gives *b*<sup>*g*</sup>*P* = (*b*−1)*F*<sub>*t*+*g*</sub>+*a*. The recurrence for *P*<sub>*j*+1</sub> is that identity rewritten. The fractional form

```math
\{b^t e\}=a(1-b^{-g})/(b-1)+b^{-g}\{b^{t+g}e\}
```

rearranges to *R*<sub>*j*</sub> = *b*<sup>−*g*</sup>(((*b*−1){*b*<sup>*t*+*g*</sup>*e*}−*a*). Modulo *b*, (*b*−1)*F*<sub>*t*</sub> ≡ −*d*<sub>*t*</sub>, so *P* ≡ *a*−*d*<sub>*t*</sub>. The difference of two distinct digits is nonzero and at most *b*−1 in absolute value, so *b* does not divide *P*.

Lemma 1.2. The weight *w* is *b*−1−*a* on an upward step and *a* on a downward step, hence 1 ≤ *w* ≤ *b*−1. The next fractional part lies in an open digit cell. On an upward step that cell lies above (*a*+1)/*b*, so (*b*−1)*y*−*a* lies in (*w*/*b*, *w*). On a downward step the same computation gives *a*−(*b*−1)*y* in (*w*/*b*, *w*). Scaling by *b*<sup>−*g*</sup> is the two-sided bound, and the sign of *R* is the sign of *a*<sub>*j*+1</sub>−*a*<sub>*j*</sub>.

Corollary 1.3. For *g* ≥ 2, |*R*| < (*b*−1)*b*<sup>−2</sup> < 1/2. In base 2, |*R*| < 2<sup>−*g*</sup> ≤ 1/2. For *b* ≥ 3 and *g* = 1 the upper bound *w*/*b* exceeds 1/2 only if *w* > *b*/2, so a non-nearest numerator requires that inequality. The listed first failures in bases 3 and 10 match a direct computation (base 10 begins (1, 1, 8) with |90*e*−244| > 1/2).

Lemma 1.4 extends the same block to every start, including starts inside a run. Write δ for the signed distance from (*b*−1)*b*<sup>*n*</sup>*x* to the integer (*b*−1)⌊*b*<sup>*n*</sup>*x*⌋+*d*<sub>*n*+1</sub>. Then *w b*<sup>−*H*−1</sup> < |δ| < *w b*<sup>−*H*</sup>. Since *H* ≥ 1, |δ| < (*b*−1)/*b*, so the distance to the other neighbouring integer is greater than 1/*b*. Both |δ| and 1−|δ| exceed *b*<sup>−*H*−1</sup>, and the distance to the nearest integer is at most |δ|. Therefore

```math
b^{-H_n-1}<\|(b-1)b^n x\|<(b-1)\,b^{-H_n}.
```

That is the cancellation control. The factor *b*−1 in the upper bound contributes at most log<sub>*b*</sub>(*b*−1) < 1 to the exponent. The lower bound loses one further factor of *b*, and nothing smaller. If δ<sub>*p*</sub> = ‖(*b*−1)*b*<sup>*p*</sup>*x*‖, then

```math
H_p<\bigl(-\log_b\delta_p\bigr)<H_p+1+\log_b(b-1),
```

so limsup (−log<sub>*b*</sub> δ<sub>*p*</sub>)/*p* = limsup *H*<sub>*p*</sub>/*p*. On the block *t*<sub>*j*</sub> ≤ *p* < *t*<sub>*j*+1</sub> one has *H*<sub>*p*</sub>/*p* = (*t*<sub>*j*+1</sub>−*p*)/*p*, which is largest at *p* = *t*<sub>*j*</sub>. Hence the two limsups in Corollary 1.5 agree.

The Lean predicate `MuStarLE b x μ` is the statement that for every ε > 0, eventually δ<sub>*p*</sub> ≥ *b*<sup>−(μ−1+ε)*p*</sup>. The sandwich shows this is equivalent to limsup *H*<sub>*p*</sub>/*p* ≤ μ−1. The definitions at `Phase64MonicQuadraticAndWindows.lean` lines 167–179 therefore satisfy

```math
\mu_*(x;b)=1+\limsup_p H_p/p=1+\limsup_j g_j/t_j
```

whenever the limsup is finite. The moving-window equivalence at lines 643–647 is the kernel theorem the note cites, and the quantitative liminf at μ = 2 is ⌈log<sub>2</sub>(β/α)⌉−1, which is ⌈log(β/α)/log 2⌉−1.

On each block the minimum of *b*<sup>*n*</sup> δ<sub>*n*</sub> lies in (*b*<sup>*t*−*g*−1</sup>, (*b*−1)*b*<sup>*t*−*g*</sup>), because every term exceeds *b*<sup>2*n*−*t*<sub>*j*+1</sub>−1</sup> and the value at *n* = *t*<sub>*j*</sub> is below (*b*−1)*b*<sup>*t*−*g*</sup>. Since *C*((*b*−1)*b*<sup>*n*</sup>) = (*b*−1) times that quantity, the liminf of *C* is infinite if and only if *t*<sub>*j*</sub>−*g*<sub>*j*</sub> → ∞.

## 2. OB-15 equivalence and both counterexamples

The endpoint convention *T*(*t*<sub>*m*</sub>) = *m*−1 and *T*(*N*) = *m* on (*t*<sub>*m*</sub>, *t*<sub>*m*+1</sub>] is the definition *T*(*N*) = #{*j* : *t*<sub>*j*</sub> < *N*}.

(ii) ⇒ (i). On (*t*<sub>*m*</sub>, *t*<sub>*m*+1</sub>] one has *T*(*N*)/log *N* ≥ *m*/log *t*<sub>*m*+1</sub>, and log *t*<sub>*m*+1</sub>/(*m*+1) → 0.

(i) ⇒ (ii). At *N* = *t*<sub>*m*</sub> the quotient is (*m*−1)/log *t*<sub>*m*</sub>.

(ii) ⇒ (iii). At least ρ*m* factors of size 1+λ give *t*<sub>*m*+1</sub> ≥ (1+λ)<sup>ρ*m*</sup>*t*<sub>1</sub>, so (log *t*<sub>*m*</sub>)/*m* stays positive along that subsequence.

(iii) ⇒ (ii) when Λ<sup>\*</sup> < ∞. Split the telescoping sum at a large index where *t*<sub>*j*+1</sub>/*t*<sub>*j*</sub> < Λ<sup>\*</sup>+1. Unmarked summands are < log(1+λ) and marked summands are < log(Λ<sup>\*</sup>+1). The marked count is *o*(*m*), so limsup (log *t*<sub>*m*</sub>)/*m* ≤ log(1+λ) for every λ > 0.

Counterexample 2.2(1) works once *t*<sub>1</sub> ≥ 2, which the note should state (Nit 2). With *t*<sub>1</sub> = 2, squaring at indices 2<sup>*i*</sup> keeps the sequence strictly increasing, only *O*(log *m*) indices are λ-marked for any fixed λ, and log *t*<sub>*m*</sub>/*m* converges to a positive constant near 0.71 along *m* = 2<sup>*i*</sup>. Thus (iii) holds and (ii) fails, and Λ<sup>\*</sup> = ∞ because the squared ratios tend to infinity.

Counterexample 2.2(2) is the pure geometric gap *g*<sub>*j*</sub> = ⌈λ′*t*<sub>*j*</sub>⌉ with 0 < λ′ < λ. Eventually no index is λ-marked, while log *t*<sub>*m*</sub> ∼ *m* log(1+λ′).

Proposition 2.3. In binary, `euler_binary_run_eventually_lt_index` says that the run starting at shift *n* has length at most *n*−1 for large *n*. In the note’s indexing that is *H*<sub>*n*</sub> ≤ *n*−1, so *g*<sub>*j*</sub> ≤ *t*<sub>*j*</sub>−1 and *t*<sub>*j*+1</sub> < 2*t*<sub>*j*</sub>. In every base, Theorem 4.1 gives an integer coordinate of size at least 1 and at most (4*k*+4)(*b*−1)*b*<sup>(*t*−*g*)/2</sup>. Combined with *k*! ≤ *Q*<sub>*k*</sub> ≤ *b*<sup>(*t*+*g*)/2</sup>, this forces *g*<sub>*j*</sub> < *t*<sub>*j*</sub>+*O*<sub>*b*</sub>(log *t*<sub>*j*</sub>) and Λ<sup>\*</sup> ≤ 2. For *e*, (i) ⇔ (iii).

The parenthetical appeal to μ(*e*) = 2 is the minor finding below. The Padé argument does not use it.

## 3. Averaging, sparse corrections, and fixed index distance

Lemma 3.1. The *K*−1 successive gaps of *S* sum to at most *m*−1, so at most ⌊(*m*−1)/(*M*+1)⌋ of them exceed *M* = ⌈4/ρ⌉. Alternate good gaps are disjoint, and *M*+1 > 4/ρ makes their number strictly larger than 3ρ*m*/8−1/2. Lemma 3.2 is the same spacing argument on ⌊*K*/*k*⌋ disjoint *k*-blocks with span ⌈2*k*/ρ⌉. A separate exact check of 200 random instances with 15 ≤ *m* ≤ 80 and ρ ∈ {1/2, 1/3, 1/4, 2/5, 1/7} found no violation. The script’s exhaustive range *m* ≤ 14 is consistent with the proof, and the proof is not limited to that range.

Corollary 3.3 then follows from Proposition 2.3: a positive density of λ-marked indices produces either many close pairs or many short clusters.

Lemma 3.4 is iteration of Lemma 1.1(2), and *q*<sub>*j*+*r*</sub> = *b*<sup>*v*−*u*</sup>*q*<sub>*j*</sub> gives both expressions for *c*. In binary the alternating signs make *c* an alternating sum of distinct powers of 2 ending in ±1, hence odd. If |*R*<sub>*j*+*r*</sub>| < 1/2, then *c* is the nearest integer to *b*<sup>*v*−*u*</sup>*R*<sub>*j*</sub>.

Proposition 6.1. Under the *o*(*m*) hypothesis, the λ-marked indices whose next marked index lies beyond distance *M* are spaced by at least *M*+1, so there are at most *m*/(*M*+1)+1 of them. All other marked indices are *o*(*m*). Telescoping and letting λ and δ tend to 0 gives

```math
\liminf T(N)/\log N\ge (M+1)/\log\Lambda^*.
```

The periodic stream with one gap ⌈*t*/2⌉ and *M* unit gaps has Λ<sup>\*</sup> = 3/2, marked indices exactly every *M*+1 steps for every λ ≤ 1/2, and *T*(*N*) ∼ (*M*+1) log *N* / log(3/2). The constant is attained. The long/short alternation has no two adjacent marked changes and still only a constant multiple of log *N*. For *e*, Λ<sup>\*</sup> ≤ 2 turns the *M* = 1 case into the constant 2/log 2, twice the constant in GF-464 and still short of OB-15.

## 4. Theorems 4.1 and 4.2

The columns match `padeDenominator` and `padeNumerator`: *Q*<sub>0</sub> = *Q*<sub>1</sub> = 1, *E*<sub>0</sub> = 1, *E*<sub>1</sub> = 3, and *V*<sub>*k*+1</sub> = (4*k*+2)*V*<sub>*k*</sub>+*V*<sub>*k*−1</sub>. The kernel identities are *Q*<sub>*k*</sub>*E*<sub>*k*+1</sub>−*Q*<sub>*k*+1</sub>*E*<sub>*k*</sub> = 2(−1)<sup>*k*</sup> and |ε<sub>*k*</sub>| < 2/*Q*<sub>*k*+1</sub>. The ratio window *Q*<sub>*k*+1</sub>/*Q*<sub>*k*</sub> ∈ (4*k*+2, 4*k*+3] for *k* ≥ 1, the sign of ε<sub>*k*</sub>, and gcd(*Q*<sub>*k*</sub>, 30) = 1 are the GF-550 paper inputs the note names. Elementarily, *Q*<sub>*k*+2</sub> = (4*k*+6)*Q*<sub>*k*+1</sub>+*Q*<sub>*k*</sub> ≥ (4*k*+6)*Q*<sub>*k*+1</sub>, and *Q*<sub>*k*</sub> ≥ *k*!. In particular *Q*<sub>2</sub> = 7 = 7*Q*<sub>1</sub> and *Q*<sub>*k*+2</sub> ≥ 10*Q*<sub>*k*+1</sub> for *k* ≥ 1. The four coordinate identities, including *Q*<sub>*k*</sub>ε<sub>*k*+1</sub>−*Q*<sub>*k*+1</sub>ε<sub>*k*</sub> = −2(−1)<sup>*k*</sup>, expand directly from the determinant.

The balanced index satisfies *k* ≥ 1 because *Q*<sub>0</sub> = *Q*<sub>1</sub> and *b*<sup>*t*+*g*</sup> ≥ *b*<sup>2</sup> ≥ 4.

**Upper bounds.** From β = (−1)<sup>*k*</sup>(*q*ε<sub>*k*</sub>−*Q*<sub>*k*</sub>*R*) and α = (−1)<sup>*k*</sup>(*Q*<sub>*k*+1</sub>*R*−*q*ε<sub>*k*+1</sub>),

```math
|\beta|<2q/Q_{k+1}+Q_k|R|<3(b-1)\,b^{(t-g)/2},
```

using *Q*<sub>*k*</sub> ≤ *b*<sup>(*t*+*g*)/2</sup> < *Q*<sub>*k*+1</sub> and |*R*| < (*b*−1)*b*<sup>−*g*</sup>. The same estimates with *Q*<sub>*k*+1</sub> ≤ (4*k*+3)*Q*<sub>*k*</sub> and *Q*<sub>*k*+2</sub> ≥ (4*k*+6)*Q*<sub>*k*+1</sub> give

```math
|\alpha|<\Bigl(4k+3+\frac1{2k+3}\Bigr)(b-1)\,b^{(t-g)/2}<(4k+4)(b-1)\,b^{(t-g)/2}.
```

Both comparisons are strict. Since *k*! ≤ *b*<sup>(*t*+*g*)/2</sup> and *g* < *t*+*O*(log *t*), one has 4*k*+4 = *O*(*t*/log *t*).

**Lower bound for α.** |*R*| > *b*<sup>−*g*−1</sup> and *Q*<sub>*k*+1</sub> > *b*<sup>(*t*+*g*)/2</sup> give *Q*<sub>*k*+1</sub>|*R*| > *b*<sup>(*t*−*g*)/2</sup>/*b*. Subtracting 2*q*/*Q*<sub>*k*+2</sub> < 2(*b*−1)*b*<sup>(*t*−*g*)/2</sup>/(4*k*+6) produces the displayed coefficient 1/*b*−2(*b*−1)/(4*k*+6), positive precisely when 4*k*+6 > 2*b*(*b*−1). For *b* = 2 this holds for every *k* ≥ 0. For *b* = 3 it starts at *k* ≥ 2. For *b* = 10 it starts at *k* ≥ 44. Below that threshold the note claims no such lower bound.

**Parity.** Both *Q*'s are odd, so 2*q* = α*Q*<sub>*k*</sub>+β*Q*<sub>*k*+1</sub> forces α ≡ β (mod 2). In binary, *q* is even and *P*, *Q*<sub>*k*</sub> and *E*<sub>*k*</sub> are odd, so *P Q*<sub>*k*</sub>−*q E*<sub>*k*</sub> is odd and β is odd; the same holds for α. The note’s sentence is one step shorter than this (Nit 3). The script checks both coordinates odd at all 2022 binary changes.

**Nonvanishing.** β = 0 forces *Q*<sub>*k*</sub> | *q* because gcd(*Q*<sub>*k*</sub>, *E*<sub>*k*</sub>) = 1. For *b* ∈ {2, 3, 10} the prime factors of *q* lie in {2, 3, 5}, while gcd(*Q*<sub>*k*</sub>, 30) = 1, so *Q*<sub>*k*</sub> > 1 is impossible. The same applies to α and *Q*<sub>*k*+1</sub>.

**The constant 6/7.** Let *m* = max(|α<sub>*k*</sub>|, |β<sub>*k*</sub>|). Then *m* ≥ *q*/*Q*<sub>*k*+1</sub> because *Q*<sub>*k*</sub> ≤ *Q*<sub>*k*+1</sub>. The strict error bounds and *Q*<sub>*k*+2</sub> ≥ 6*Q*<sub>*k*+1</sub> give |2*R*| < (7/3)*m*/*Q*<sub>*k*+1</sub>, hence *m*<sup>2</sup> > (6/7)*q*|*R*|. The inequality is strict because |ε<sub>*k*</sub>| < 2/*Q*<sub>*k*+1</sub> is strict, including at *k* = 0 where *Q*<sub>2</sub> = 7 > 6.

The constant does not break at small *k*. Replacing 6 by the true minimum ratio *Q*<sub>*k*+2</sub>/*Q*<sub>*k*+1</sub> ≥ 7 gives the stronger universal bound

```math
\max(|\alpha_k|,|\beta_k|)^2>\tfrac78\,q\,|qe-P|
```

for every *k* ≥ 0, by the same multiplication. Thus any pair that satisfied the note’s inequality with 6/7 replaced by a number ≤ 7/8 is allowed by the note, and no pair can fall to 6/7 or below. An exact scan of all same-parity coordinates with max(|α|, |β|) ≤ 24 and *k* ≤ 7, against the enclosure from 80!, found no violation of 7/8. The closest shape in that scan is *k* = 0, (α, β) = (1, 1), *q* = 1, *P* = 2, where the ratio is 1/|*e*−2| > 7/5. For literal changes the balanced index is at least 1, where the ratio *Q*<sub>*k*+2</sub>/*Q*<sub>*k*+1</sub> is at least 10 and the method constant is larger still. The note’s 6/7 is valid on every basis, including *k* = 0.

For a literal change, |*R*| > *b*<sup>−*g*−1</sup> turns the floor into

```math
\max(|\alpha|,|\beta|)>\sqrt{\tfrac67(b-1)\,b^{t-g-1}}=\sqrt{\tfrac67\cdot\frac{b-1}b}\,b^{(t-g)/2}.
```

A sieve that needs both coefficients at most *U* therefore sees only

```math
t-g<2\log_b U+1+\log_b\bigl(7/(6(b-1))\bigr).
```

Proposition 4.4. The three error terms are bounded by 1/(2*k*+1), 1/((2*k*+1)(2*k*+3)) and 1/(2*k*+3), which sum to (4*k*+5)/((2*k*+1)(2*k*+3)) < 1/*k* for *k* ≥ 1. So |Δ<sub>*k*</sub>| < 1 is guaranteed by this estimate only for *U*<sup>2</sup> ≤ *k*, and Theorem 4.2 then forces *C*(*q*) < 7*k*/6.

## 5. Shadow, valuations, and the factorial window

Lemma 5.1. Each *S*<sub>*i*</sub> has determinant −1 and carries (*Q*<sub>*i*−1</sub>, *Q*<sub>*i*</sub>) to (*Q*<sub>*i*</sub>, *Q*<sub>*i*+1</sub>). The cross identity αβ″−α″β = 2(−1)<sup>*k*</sup>*q c* is the expansion of the rank-one update by *c*; the leading bar in the display is a typesetting slip (Nit 1), and the signed identity is what the script checks.

Proposition 5.2. Reducing (*q*′, *P*′) ≡ (0, *c*) modulo *b*<sup>*v*−*u*</sup> gives the two congruences. Theorem 4.1 supplies |β′| < 3(*b*−1)*b*<sup>(*v*−*g*′)/2</sup>, so the centred-residue regime holds once the modulus exceeds 6(*b*−1)*b*<sup>(*v*−*g*′)/2</sup>. For an adjacent pair this is *g*<sub>*j*</sub>+*g*<sub>*j*+1</sub> > *t*<sub>*j*</sub>+2 log<sub>*b*</sub>(6(*b*−1)). Minimal λ-marks contribute (2λ+λ<sup>2</sup>)*t*<sub>*j*</sub>, which exceeds *t*<sub>*j*</sub> for large *t*<sub>*j*</sub> exactly when λ > √2−1. At λ = √2−1 the same minimal marks produce only *t*<sub>*j*</sub>+*O*(1), which does not absorb the constant 2 log<sub>*b*</sub>(6(*b*−1)). The threshold is sharp for this sufficient condition. The cluster form (1+λ)<sup>*r*+1</sup> > 2 is the same computation with *v* ≥ (1+λ)<sup>*r*</sup>*u* and *g*<sub>*j*+*r*</sub> ≥ λ*v*.

In binary, *r* = 1 forces *c* = ±1, so the centred residue of *Q*<sub>*k*′</sub> modulo 2<sup>*g*<sub>*j*</sub></sup> has absolute value < 3·2<sup>(*t*<sub>*j*+1</sub>−*g*<sub>*j*+1</sub>)/2</sup>. With *h* = ⌈(*t*<sub>*j*+1</sub>−*g*<sub>*j*+1</sub>)/2+log<sub>2</sub> 3⌉, bits *h* through *g*<sub>*j*</sub>−1 agree.

Proposition 5.3. The band of *R*<sub>*j*+*r*</sub> selects *c* as the nearest integer to *b*<sup>*v*−*u*</sup>*R*<sub>*j*</sub> whenever |*R*<sub>*j*+*r*</sub>| < 1/2, and every other integer lies at distance greater than 1/2. The binary specializations *c* = σ<sub>*j*</sub> and *c* = σ<sub>*j*</sub>(2<sup>*g*<sub>*j*+1</sub></sup>−1) match Lemma 3.4, and |*R*<sub>*j*+1</sub>| = 1−2<sup>*g*<sub>*j*</sub></sup>|*R*<sub>*j*</sub>| rearranges to the stated band for 2<sup>*g*<sub>*j*</sub></sup>|*R*<sub>*j*</sub>|. Because gcd(*Q*<sub>*k*′</sub>, 30) = 1, a prime ℓ ∈ {2, 3, 5} that divides the modulus to order *v*<sub>ℓ</sub>(*c*)+1 fixes *v*<sub>ℓ</sub>(α′) = *v*<sub>ℓ</sub>(β′) = *v*<sub>ℓ</sub>(*c*). Primes among {2, 3, 5} that do not divide *b* do not appear in the modulus. In binary with *r* = 1 one has *c* = ±1, so the valuation information is oddness. Every identity in Lemmas 3.4 and 5.1 and every congruence in Proposition 5.2 depends on the digits only through *P* and *c*. It holds for every real with that run pattern.

Proposition 6.1 was re-derived in §3. The fixed-*M* conclusion is sharp, and it improves only the constant in front of log *N*.

**Theorem 7.2 / 7.4, the window count.** *A*<sub>*s*</sub> = Σ<sub>*i*≤*s*</sub> *s*!/*i*! satisfies the stated recurrence, and the series tail gives 1/(*s*+1) < τ<sub>*s*</sub> < 1/*s* for *s* ≥ 1. The identities *N*<sub>*s*</sub> = *s*!*R*−*q*τ<sub>*s*</sub>, *N*<sub>0</sub> = *q*−*P* and *N*<sub>*s*+1</sub> = (*s*+1)*N*<sub>*s*</sub>+*q* are algebraic. For a literal numerator of *e*, ⌊*b*<sup>*t*</sup>*e*⌋ ≥ 2*b*<sup>*t*</sup>, so *P* ≥ 2*q* and *N*<sub>0</sub> < 0. If *R* < 0 then |*N*<sub>*s*</sub>| > *q*τ<sub>*s*</sub> > *q*/(*s*+1). If *R* > 0 then *N*<sub>*s*</sub> is strictly increasing, and a strict crossing *N*<sub>*s*</sub> < 0 ≤ *N*<sub>*s*+1</sub> forces |*N*<sub>*s*</sub>| ≤ *q*/(*s*+1), with equality exactly when *N*<sub>*s*+1</sub> = 0. The first binary change, *q* = 2 and *P* = 5 = *A*<sub>2</sub>, is that equality case: *N*<sub>2</sub> = 0 and |*N*<sub>1</sub>| = 1.

The map *P* ↦ *q A*<sub>*s*</sub>−*P s*! is a bijection from ℤ onto the residue class *q A*<sub>*s*</sub>+*s*!ℤ. The literal band

```math
I=\sigma\bigl(w b^{-g-1},\, w b^{-g}\bigr)
```

has length *w*(*b*−1)/*b*<sup>*g*+1</sup> ≤ (*b*−1)<sup>2</sup>/*b*<sup>2</sup> < 1. The values for *b* = 2, 3, 10, 100, 1000 are 1/4, 4/9, 81/100, 9801/10000 and 998001/1000000. The image window therefore has length *s*! times a number strictly less than 1, while admissible integers are spaced *s*! apart. An open interval shorter than the spacing contains at most one point of the class. It contains at least one because *R*<sub>*j*</sub> lies in the open band, so *N*<sub>*s*</sub>(*P*<sub>*j*</sub>) lies in the open window. The count is exactly one for every *s* ≥ 0, every base *b* ≥ 2 and every literal change. No *s* admits two admissible integers, and no *s* admits zero. Large *s* does not change the ratio of window length to spacing.

Proposition 7.3. The forward inclusion is Theorem 4.1. Conversely, |2*R*| ≤ |α||ε<sub>*k*</sub>|+|β||ε<sub>*k*+1</sub>| and *Q*<sub>*k*+2</sub> > (4*k*+6)*b*<sup>(*t*+*g*)/2</sup> give |*R*| < (4*k*+5)(*b*−1)*b*<sup>−*g*</sup>. Whenever that upper bound is < 1/2, Lemma 1.4 lifts it to a run longer than *g*−1−log<sub>*b*</sub>((4*k*+5)(*b*−1)). The lost length is log<sub>*b*</sub>((4*k*+5)(*b*−1))+1 = *O*(log<sub>*b*</sub> *k*). Under 6(*b*−1)(4*k*+3) < *b*<sup>*g*</sup> one has *Q*<sub>*k*</sub> > 2|β|, so β is the centred residue of −(−1)<sup>*k*</sup>*q E*<sub>*k*</sub> modulo *Q*<sub>*k*</sub>, and the denominator equation determines at most one α.

Theorem 7.4 is the assembly of these three constraints: pattern-wide algebra (Proposition 5.3(4)), an exact band (Theorem 7.2), and a band shortened by *O*(log<sub>*b*</sub> *k*) digits (Proposition 7.3). Each is satisfied throughout a digit cylinder, or throughout a cylinder that differs from it by *O*(log<sub>*b*</sub> *k*) digits. Finitely many such constraints do not separate *e* from the other points of that cylinder. The hybrid control is the finite illustration: internal identities survive past the copied prefix, and the *e*-Padé box fails at the first synthetic run (400, 200, 48).

## 6. Near-doubling and evidence labels

Corollary 8.1 matches GF-550 (1). For *g*<sub>*j*</sub> ≥ 2, Corollary 1.3 makes *P*<sub>*j*</sub> nearest and Lemma 1.1 makes *b* not divide *P*<sub>*j*</sub>, so *n* = *t*<sub>*j*</sub> is a primitive hit for *s* = *b*−1. The cost satisfies *C*(*q*<sub>*j*</sub>) < (*b*−1)<sup>2</sup>*b*<sup>*t*−*g*</sup> ≤ *U* with *U* = (*b*−1)<sup>2</sup>*b*<sup>*K*</sup>. GF-550 bounds the primitive count by *O*<sub>*b*,*s*</sub>(*U* log(2*U*)(1+log<sub>2</sub><sup>\*</sup> *X*)). Here log(2*U*) = *O*<sub>*b*</sub>(*K*+1), and the at most *K*+1 changes with *g*<sub>*j*</sub> = 1 and *t*<sub>*j*</sub> ≤ *K*+1 are absorbed in the same expression. Proposition 2.3 gives *t*<sub>*m*</sub> ≤ *A*<sub>*b*</sub> 3<sup>*m*</sup> eventually, so log<sup>\*</sup> *t*<sub>*m*</sub> ≤ log<sup>\*</sup> *m*+*O*(1). Substituting *K* = (1−ε) log<sub>*b*</sub> *m* produces the density-zero display. The unrestricted GF-550 count in bases prime to 30 is the weaker *O*<sub>*b*,*s*,*U*</sub>(log(2+*X*)) bound; primitivity is what imports the log-star form, and literal changes are primitive in every base.

Evidence labels, checked against the claims they decorate:

| Claim | Label in the note | Assessment |
|---|---|---|
| OB-15, μ<sub>\*</sub> < 2, μ<sub>\*</sub> = 1, *C*((*b*−1)*b*<sup>*n*</sup>) → ∞ | `Open` | Correct. The reductions to (L1)–(L3) are proved; the lines themselves are not. |
| Lemmas 1.1–1.4, Theorems 2.1, 4.1, 4.2, 7.2, 7.4, Propositions 5.3, 6.1, 7.3, Corollaries 1.5 and 8.1 | `Paper proof`, with finite checks separated | Correct. Kernel inputs are named: `pade_determinant`, `pade_error_lt`, and the two moving-window theorems. |
| Binary run bound inside Proposition 2.3 | `Lean-supported paper proof` | Correct. `euler_binary_run_eventually_lt_index` gives *H*<sub>*n*</sub> ≤ *n*−1 eventually. |
| Shallit’s bounded partial quotients for Σ *u*<sup>−2<sup>*k*</sup></sup> | `External input` | Correct, and the note asks for a recheck of the exact statement. |
| Bad approximability of S3, and the conclusion drawn from it | `Conditional` | Correct. The inequality *q*‖*q x*/256‖ ≥ *q*‖*q x*‖/256 is valid, so division by 256 preserves the property once the external input is granted. |
| μ<sub>\*</sub>(S3; 2) = 2 and *T*(*N*) = *O*(log *N*) | unconditional `Paper proof` | Correct from the placement of the 1-bits, without Shallit. |
| Digit statistics, costs, partial quotients of truncations, hybrid box location | `Finite certificate` | Correct, and they match the replay. The partial quotient 3854 of the S3 truncation is not used as a test of bad approximability. |
| Remark 10.2 | `Open`, marked as heuristic | Correct. |

S1 shows that μ<sub>\*</sub> < 2 can coexist with *T*(*N*) ≍ log *N*. S4 has *T*(*N*) ≍ *N*/log *N*, hence superlogarithmic transitions, while *g*/*t* → 1 along the sparse jumps and *t*−*g* = 8 infinitely often, so μ<sub>\*</sub> = 2 and liminf *C* < ∞. The two targets are independent. No benchmark row is touched.

## Findings

### Minor

**M1. The clause “the same bound is classical from μ(*e*) = 2” attributes the wrong classical statement.** Proposition 2.3, after the display *g*<sub>*j*</sub> < *t*<sub>*j*</sub>+*O*<sub>*b*</sub>(log *t*<sub>*j*</sub>).

The Padé paragraph already proves *g*<sub>*j*</sub> < *t*<sub>*j*</sub>+*O*<sub>*b*</sub>(log *t*<sub>*j*</sub>). The irrationality-measure statement μ(*e*) = 2 yields only *g*<sub>*j*</sub> ≤ (1+ε)*t*<sub>*j*</sub> for every ε > 0. The stronger *O*(log *t*) form is classical from the continued fraction of *e*, whose partial quotients satisfy *a*<sub>*n*</sub> = *O*(*n*), and it is also the Padé bound just proved.

Fix: delete the sentence, or replace it by the distinction above. No hypothesis of Proposition 2.3 changes.

### Nits

**N1. Stray absolute-value bar on the cross identity.** The display reads `|\alpha\beta''-\alpha''\beta=2(-1)^k q_j c`. The identity is signed. Delete the leading `|`. The script checks `al*bel_ - all_*be == 2*sg*q*c`.

**N2. Counterexample 2.2(1) needs an initial term.** State *t*<sub>1</sub> ≥ 2. With *t*<sub>1</sub> = 1 the first squaring is not strictly increasing. With *t*<sub>1</sub> = 2 the construction is strictly increasing, (iii) holds, and (ii) fails.

**N3. Binary oddness is one sentence short.** Theorem 4.1’s proof says that *q* even and *P* odd force α and β odd. Both-even coordinates also satisfy 2*q* = α*Q*<sub>*k*</sub>+β*Q*<sub>*k*+1</sub>. Add: *E*<sub>*k*</sub> is odd, so *P Q*<sub>*k*</sub>−*q E*<sub>*k*</sub> is odd, and likewise for α. The congruence α ≡ β (mod 2) is already complete.

**N4. The hybrid box test treats *t* < *g* as inside the box.** In `scripts/phase65_w1_e3a_euler_literal_opus.py` the flag `inbox` is set true whenever *t* < *g*, without the comparison used in section D. For λ = 1/2 one has *g* = ⌈*t*/2⌉ ≤ *t*, so the published witness is unaffected: (399, 1) and (400, 200, 48) are tested by the real inequalities. Use the section D branch if *t* < *g*.

**N5. The ratio bound for S3 and S4 is printed and not asserted.** Section C calls `check` on *t*<sub>*j*+1</sub> ≤ 3*t*<sub>*j*</sub> for names starting with S1 or S2 only. The current stdout reports `ratio <= 3: True` for S3 and S4 as well, in agreement with the note. Pass those two through `check` as well.

## Scope of this review

The audited note and script were not modified. Cross-provider AI review is internal review and is not independent human peer review.
